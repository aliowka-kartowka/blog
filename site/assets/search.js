const search = document.querySelector('#search');
const topic = document.querySelector('#topic');
const requestedTopic = new URLSearchParams(location.search).get('topic');
if (requestedTopic && topic) {
  if (![...topic.options].some(option => option.value === requestedTopic)) {
    const option = new Option(requestedTopic, requestedTopic);
    topic.add(option);
  }
  topic.value = requestedTopic;
}
function filterPosts() {
  const query = search.value.trim().toLocaleLowerCase();
  let count = 0;
  document.querySelectorAll('[data-post]').forEach(post => {
    const matches = post.textContent.toLocaleLowerCase().includes(query) &&
      (!topic.value || post.dataset.topics.split('|').includes(topic.value));
    post.hidden = !matches;
    if (matches) count++;
  });
  const empty = document.querySelector('#empty');
  empty.hidden = count > 0;
  empty.textContent = topic.value === 'AI' && count === 0 && !query
    ? 'This world is still being built. AI stories are on the workbench — explore another topic for now.'
    : 'No stories match. Try another search or topic.';
}
search?.addEventListener('input', filterPosts);
topic?.addEventListener('change', filterPosts);
if (search && topic) filterPosts();

// Enhance the native select so its open panel matches the workshop theme.
// Keep the select as a working fallback when JavaScript is unavailable.
if (topic) {
  const picker = document.createElement('details');
  picker.className = 'topic-picker';
  const trigger = document.createElement('summary');
  trigger.id = 'topic-trigger';
  trigger.setAttribute('aria-label', 'Topic');
  const panel = document.createElement('div');
  panel.className = 'topic-options';
  panel.setAttribute('role', 'group');
  panel.setAttribute('aria-label', 'Topics');
  const choices = [...topic.options].map(option => {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = option.textContent;
    button.dataset.value = option.value;
    button.addEventListener('click', () => {
      topic.value = option.value;
      topic.dispatchEvent(new Event('change', { bubbles: true }));
      picker.open = false;
      trigger.focus();
    });
    panel.append(button);
    return button;
  });
  function syncTopic() {
    trigger.textContent = topic.selectedOptions[0].textContent;
    trigger.setAttribute('aria-label', 'Topic: ' + trigger.textContent);
    choices.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.value === topic.value)));
  }
  picker.append(trigger, panel);
  topic.after(picker);
  topic.hidden = true;
  document.querySelector('label[for="topic"]').htmlFor = trigger.id;
  topic.addEventListener('change', syncTopic);
  picker.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      picker.open = false;
      trigger.focus();
    }
    if (picker.open && ['ArrowDown', 'ArrowUp', 'Home', 'End'].includes(event.key)) {
      event.preventDefault();
      const index = choices.indexOf(document.activeElement);
      const next = event.key === 'Home' ? 0 : event.key === 'End' ? choices.length - 1
        : (index + (event.key === 'ArrowDown' ? 1 : -1) + choices.length) % choices.length;
      choices[next].focus();
    }
  });
  document.addEventListener('click', event => {
    if (!picker.contains(event.target)) picker.open = false;
  });
  picker.addEventListener('focusout', event => {
    if (!picker.contains(event.relatedTarget)) picker.open = false;
  });
  syncTopic();
}
