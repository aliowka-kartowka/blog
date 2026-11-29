const search = document.querySelector('#search');
const topic = document.querySelector('#topic');
function filterPosts() {
  const query = search.value.trim().toLocaleLowerCase();
  let count = 0;
  document.querySelectorAll('[data-post]').forEach(post => {
    const matches = post.textContent.toLocaleLowerCase().includes(query) &&
      (!topic.value || post.dataset.topics.split('|').includes(topic.value));
    post.hidden = !matches;
    if (matches) count++;
  });
  document.querySelector('#empty').hidden = count > 0;
}
search?.addEventListener('input', filterPosts);
topic?.addEventListener('change', filterPosts);
