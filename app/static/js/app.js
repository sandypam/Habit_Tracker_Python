function sortableHabits() {
  return {
    init() {
      const list = document.getElementById('sortable-list');
      if (!list) return;
      let dragged = null;

      list.querySelectorAll('.sortable-item').forEach(item => {
        item.addEventListener('dragstart', () => {
          dragged = item;
          item.classList.add('dragging');
        });
        item.addEventListener('dragend', () => {
          item.classList.remove('dragging');
          const order = [...list.querySelectorAll('.sortable-item')].map(el => Number(el.dataset.id));
          fetch('/habits/reorder', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ order })
          });
        });
        item.addEventListener('dragover', e => {
          e.preventDefault();
          const target = e.currentTarget;
          if (dragged && dragged !== target) {
            const rect = target.getBoundingClientRect();
            const next = (e.clientY - rect.top) / (rect.bottom - rect.top) > 0.5;
            list.insertBefore(dragged, next ? target.nextSibling : target);
          }
        });
      });
    }
  }
}

document.addEventListener('alpine:init', () => {
  Alpine.data('sortableHabits', sortableHabits);
});
