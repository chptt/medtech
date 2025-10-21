export function Card({ icon, label, link }) {
  const card = document.createElement('div');
  card.className = 'card';

  const iconEl = document.createElement('span');
  iconEl.className = 'icon';
  iconEl.innerHTML = icon;

  const linkEl = document.createElement('a');
  linkEl.href = link;
  linkEl.textContent = label;

  card.appendChild(iconEl);
  card.appendChild(linkEl);
  return card;
}
