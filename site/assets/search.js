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
