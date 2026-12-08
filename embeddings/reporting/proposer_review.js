const storageKey = 'proposer-evaluation-fixture-v1';
const venues = {kalshi: 'Kalshi', polyus: 'Polymarket US'};
const relationships = {
  identical: 'Identical · YES pays on the same outcomes',
  complementary: 'Complementary · YES pays on opposite outcomes',
  basket: 'Basket · disjoint legs together cover one market',
};
const picker = document.querySelector('#pair-picker');
const download = document.querySelector('#download');
const error = document.querySelector('#error');
const status = document.querySelector('#review-status');
const panel = document.querySelector('#active-pair');
let active;
let cases = [];

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function button(text, callback, className) {
  const node = element('button', text, className);
  node.type = 'button';
  node.addEventListener('click', callback);
  return node;
}

async function request(path, body) {
  const response = await fetch(path, body === undefined ? undefined : {
    method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body),
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || 'Could not read the review data.');
  return data;
}

function readSaved() {
  const value = JSON.parse(localStorage.getItem(storageKey) || '[]');
  if (!Array.isArray(value)) throw new Error('Saved evaluation data is invalid.');
  return value;
}

function store(next) {
  localStorage.setItem(storageKey, JSON.stringify(next));
  cases = next;
  updateSet();
}

function saveCase(buildCase) {
  const next = readSaved();
  const index = next.findIndex(item => item.id === active.id);
  const value = buildCase(next[index] || active);
  if (index < 0) next.push(value);
  else next[index] = value;
  store(next);
  return value;
}

function pairName(caseItem) {
  const {kalshi_event, polyus_event} = caseItem;
  return (kalshi_event.title || kalshi_event.event_uid) + ' × ' + (polyus_event.title || polyus_event.event_uid);
}

function updateSet() {
  const placeholder = element('option', 'Choose a saved event pair');
  placeholder.value = '';
  picker.replaceChildren(placeholder);
  for (const item of cases) {
    const option = element('option', pairName(item) + (item.expected === undefined ? ' · unreviewed' : ' · reviewed'));
    option.value = item.id;
    picker.append(option);
  }
  picker.value = cases.some(item => item.id === active?.id) ? active.id : '';
  download.disabled = !cases.length;
  const reviewed = cases.filter(item => item.expected !== undefined).length;
  document.querySelector('#progress').textContent = `${reviewed} of ${cases.length} pairs reviewed`;
}

function marketFieldset(venue, event) {
  const field = element('fieldset', undefined, 'market-venue');
  field.append(element('legend', venues[venue]));
  field.append(element('h3', event.title || event.event_uid), element('small', event.event_uid));
  for (const market of event.markets) {
    const card = element('div', undefined, 'market-review-card');
    const label = element('label', undefined, 'market-choice');
    const input = element('input');
    input.type = 'checkbox';
    input.name = venue + '_legs';
    input.value = market.market_uid;
    const name = market.market_title || market.yes_means || market.market_uid;
    label.append(input, element('span', name));
    card.append(label, element('small', market.market_uid));
    if (market.yes_means) card.append(element('small', 'YES means ' + market.yes_means));
    if (market.close_time_ms !== null) {
      const close = new Date(market.close_time_ms);
      if (Number.isFinite(close.getTime())) {
        card.append(element('small', 'Closes ' + close.toISOString().replace('T', ' ').replace(/\.\d+Z$/, ' UTC')));
      }
    }
    const rules = element('details');
    rules.append(element('summary', 'Settlement rules for ' + name),
                 element('p', market.rules || 'Rules are unavailable in this snapshot.', 'market-rules'));
    card.append(rules);
    field.append(card);
  }
  return field;
}

function matchKey(match) {
  return JSON.stringify([match.relationship, [...match.kalshi_legs].sort(), [...match.polyus_legs].sort()]);
}

function describe(caseItem, match, target) {
  target.append(element('strong', relationships[match.relationship]));
  for (const [venue, name] of Object.entries(venues)) {
    const markets = new Map(caseItem[venue + '_event'].markets.map(market => [market.market_uid, market]));
    const legs = match[venue + '_legs'].map(uid => {
      const market = markets.get(uid);
      return market?.market_title ? `${market.market_title} (${uid})` : uid;
    });
    target.append(element('small', name + ' · ' + legs.join(', ')));
  }
}

async function revealSuggestions(container, caseItem, onAccept) {
  const params = new URLSearchParams({
    kalshi: caseItem.kalshi_event.event_uid, polyus: caseItem.polyus_event.event_uid,
  });
  const data = await request('/api/proposer-suggestions?' + params);
  const rules = new Map([...caseItem.kalshi_event.markets, ...caseItem.polyus_event.markets]
    .map(market => [market.market_uid, market.rules_hash]));
  const usable = data.suggestions.filter(match => [...match.kalshi_legs, ...match.polyus_legs]
    .every(uid => rules.get(uid) && rules.get(uid) === match.rules_hashes[uid]));
  if (!data.configured) container.append(element('p', 'No saved proposer match store is configured.'));
  else if (!data.suggestions.length) container.append(element('p', 'No saved suggestions for this pair.'));
  const stale = data.suggestions.length - usable.length;
  if (stale) container.append(element('p', `${stale} saved suggestion(s) use different or unverified rules versions.`));
  for (const suggestion of usable) {
    const card = element('div', undefined, 'market-review-card');
    describe(caseItem, suggestion, card);
    if (suggestion.explanation.summary) card.append(element('p', suggestion.explanation.summary));
    card.append(element('small', 'Proposer run ' + suggestion.run_id));
    const add = button('Add suggested match', () => onAccept({
      relationship: suggestion.relationship, kalshi_legs: suggestion.kalshi_legs, polyus_legs: suggestion.polyus_legs,
    }));
    add.setAttribute('aria-label', 'Add suggested match ' + [...suggestion.kalshi_legs, ...suggestion.polyus_legs].join(' and '));
    card.append(add);
    container.append(card);
  }
}

function showCase(caseItem, focus = false) {
  active = caseItem;
  updateSet();
  panel.replaceChildren();
  error.textContent = '';
  if (!caseItem) return;
  const current = cases.find(item => item.id === caseItem.id);

  const matches = [...(current?.expected || [])];
  const heading = element('h2', pairName(caseItem));
  heading.tabIndex = -1;
  const savedState = element('p');
  const first = element('section', undefined, 'evaluation');
  first.append(heading, savedState);
  if (current?.expected === undefined) {
    const queue = button('Save as unreviewed', () => {
      try {
        saveCase(value => value);
        savedState.textContent = 'Unreviewed · saved in the evaluation set';
        queue.hidden = true;
        status.textContent = 'Pair saved for review.';
        heading.focus();
      } catch (err) { error.textContent = err.message; }
    });
    if (!current) first.append(queue);
  }
  savedState.textContent = current ? (current.expected === undefined ? 'Unreviewed · saved in the evaluation set' :
    `Reviewed · ${current.expected.length} saved match(es)`) : 'Unreviewed';
  panel.append(first);

  const editor = element('form', undefined, 'evaluation');
  editor.append(element('h2', 'Compare contracts'));
  const sides = element('div', undefined, 'market-venues');
  sides.append(marketFieldset('kalshi', caseItem.kalshi_event), marketFieldset('polyus', caseItem.polyus_event));
  const controls = element('div', undefined, 'sample-controls');
  const relationshipLabel = element('label', 'Relationship');
  const relationship = element('select');
  relationship.name = 'relationship';
  for (const [value, text] of Object.entries(relationships)) {
    const option = element('option', text);
    option.value = value;
    relationship.append(option);
  }
  relationshipLabel.append(relationship);
  const addMatch = element('button', 'Add selected match');
  addMatch.type = 'submit';
  controls.append(relationshipLabel, addMatch);
  const matchError = element('p');
  matchError.className = 'review-error';
  matchError.setAttribute('role', 'alert');
  editor.append(sides, controls, matchError);
  panel.append(editor);

  const suggestions = element('details', undefined, 'evaluation');
  suggestions.append(element('summary', 'Show saved proposer suggestions'));
  const suggestionStatus = element('p');
  suggestionStatus.setAttribute('role', 'status');
  const suggestionBody = element('div');
  suggestions.append(suggestionStatus, suggestionBody);
  suggestions.addEventListener('toggle', async () => {
    if (!suggestions.open || suggestions.dataset.loaded) return;
    suggestions.dataset.loaded = 'true';
    suggestionStatus.textContent = 'Loading saved suggestions…';
    try {
      await revealSuggestions(suggestionBody, caseItem, appendMatch);
      suggestionStatus.textContent = '';
    } catch (err) { suggestionStatus.textContent = err.message; }
  });
  first.after(suggestions);

  const review = element('form', undefined, 'evaluation');
  review.append(element('h2', 'Your review'));
  const list = element('div', undefined, 'review-matches');
  const notesLabel = element('label', 'Review notes');
  const notes = element('textarea');
  notes.name = 'review_notes';
  notes.rows = 3;
  notes.value = current?.review_notes || '';
  notesLabel.append(notes);
  const confirmation = element('label', undefined, 'market-choice');
  const confirmed = element('input');
  confirmed.type = 'checkbox';
  confirmed.name = 'review_complete';
  confirmed.required = true;
  confirmation.append(confirmed, element('span', 'I checked the settlement rules and listed every valid match for these two events.'));
  const save = element('button', undefined, 'primary');
  save.type = 'submit';
  review.append(list, notesLabel, confirmation, save);
  panel.append(review);

  function renderMatches() {
    list.replaceChildren();
    if (!matches.length) list.append(element('p', 'No matches selected.'));
    for (const [index, match] of matches.entries()) {
      const card = element('div', undefined, 'market-review-card');
      describe(caseItem, match, card);
      const remove = button('Remove match', () => {
        matches.splice(index, 1);
        confirmed.checked = false;
        renderMatches();
        (list.querySelectorAll('button')[index] || list.querySelector('button') || notes).focus();
        status.textContent = 'Match removed from this review.';
      });
      remove.setAttribute('aria-label', 'Remove match ' + [...match.kalshi_legs, ...match.polyus_legs].join(' and '));
      card.append(remove);
      list.append(card);
    }
    save.textContent = matches.length ? 'Save reviewed case' : 'Save as reviewed no match';
  }

  function appendMatch(match) {
    const [a, b] = [match.kalshi_legs.length, match.polyus_legs.length].sort((x, y) => x - y);
    const countsValid = match.relationship === 'basket' ? a === 1 && b >= 2 : a === 1 && b === 1;
    if (!countsValid) {
      matchError.textContent = match.relationship === 'basket'
        ? 'Select one contract from one venue and at least two from the other.'
        : 'Select exactly one contract from each venue.';
      relationship.focus();
      return false;
    }
    if (matches.some(previous => matchKey(previous) === matchKey(match))) {
      status.textContent = 'This match is already in your review.';
      return false;
    }
    matches.push(match);
    confirmed.checked = false;
    matchError.textContent = '';
    renderMatches();
    status.textContent = 'Match added to your review. Save the case when you finish checking it.';
    return true;
  }

  editor.addEventListener('submit', event => {
    event.preventDefault();
    const form = new FormData(editor);
    if (appendMatch({relationship: form.get('relationship'),
                     kalshi_legs: form.getAll('kalshi_legs'), polyus_legs: form.getAll('polyus_legs')})) {
      editor.querySelectorAll('input:checked').forEach(input => { input.checked = false; });
    }
  });

  review.addEventListener('submit', async event => {
    event.preventDefault();
    if (editor.querySelector('input:checked')) {
      matchError.textContent = 'Add or clear the selected contract legs before saving your review.';
      addMatch.focus();
      return;
    }
    const selected = structuredClone(caseItem);
    selected.expected = [...matches];
    if (notes.value.trim()) selected.review_notes = notes.value.trim();
    else delete selected.review_notes;
    save.disabled = true;
    error.textContent = '';
    try {
      const validated = await request('/api/proposer-fixture', {cases: [selected]});
      if (active !== caseItem) return;
      const saved = saveCase(() => validated.cases[0]);
      showCase(saved, true);
      status.textContent = saved.expected.length ? 'Reviewed case saved.' : 'Reviewed no-match case saved.';
    } catch (err) { error.textContent = err.message; }
    finally { save.disabled = false; }
  });
  renderMatches();
  if (focus) heading.focus();
}

picker.addEventListener('change', () => {
  const item = cases.find(item => item.id === picker.value);
  if (item) showCase(item, true);
});
document.querySelector('#starter').addEventListener('click', async () => {
  try {
    const starter = await request('/api/proposer-fixture');
    const next = readSaved();
    const ids = new Set(next.map(item => item.id));
    store(next.concat(starter.cases.filter(item => !ids.has(item.id))));
    if (!active) showCase(cases[0], true);
    status.textContent = 'Starter cases are in your evaluation set.';
  } catch (err) { error.textContent = err.message; }
});
document.querySelector('#open-form').addEventListener('submit', async event => {
  event.preventDefault();
  try {
    const file = event.currentTarget.elements.fixture.files[0];
    const validated = await request('/api/proposer-fixture', JSON.parse(await file.text()));
    if (readSaved().length && !window.confirm('Replace the working set with this fixture? Download the current set first to keep a copy.')) return;
    store(validated.cases);
    showCase(cases[0], true);
    status.textContent = 'Fixture opened.';
  } catch (err) { error.textContent = err.message; }
});
download.addEventListener('click', async () => {
  try {
    const fixture = await request('/api/proposer-fixture', {cases: readSaved()});
    const link = element('a');
    link.href = URL.createObjectURL(new Blob([JSON.stringify(fixture, null, 2) + '\n'], {type: 'application/json'}));
    link.download = 'proposer-evaluation.json';
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
    status.textContent = 'Evaluation fixture downloaded.';
  } catch (err) { error.textContent = err.message; }
});

async function start() {
  try {
    cases = readSaved();
    updateSet();
    const params = new URLSearchParams(location.search);
    if (!params.has('query') || !params.has('candidate')) {
      showCase(cases[0]);
      return;
    }
    status.textContent = 'Loading contracts…';
    const pair = await request('/api/proposer-case?' + params);
    showCase(pair, true);
    status.textContent = '';
  } catch (err) {
    status.textContent = '';
    error.textContent = err.message;
  }
}

start();
