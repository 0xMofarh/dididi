function formatNumber(num) {
  if(num >= 1000000) return (num/1000000).toFixed(0) + 'M';
  if(num >= 1000) return (num/1000).toFixed(0) + 'K';
  return num;
}

const counters = document.querySelectorAll('.counter');

counters.forEach(counter => {
  let target = +counter.dataset.target;
  let count = 0;
  let step = Math.ceil(target / 200);

  function updateCounter() {
    count += step;
    if (count < target) {
      counter.textContent = '+' + formatNumber(count);
      requestAnimationFrame(updateCounter);
    } else {
      counter.textContent = '+' + formatNumber(target);
    }
  }

  const observer = new IntersectionObserver(entries => {
    if (entries[0].isIntersecting) {
      updateCounter();
      observer.disconnect();
    }
  }, { threshold: 0.5 });

  observer.observe(counter);
});

  const items = document.querySelectorAll('.slide-right, .slide-left');

  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if(entry.isIntersecting){
        entry.target.classList.add('slide-in');
        observer.unobserve(entry.target); 
      }
    });
  }, { threshold: 0.3 });

  items.forEach(item => observer.observe(item));