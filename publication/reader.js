(() => {
  const find = document.getElementById('find');
  if (document.querySelector('#home.hero')) {
    const redirect = () => {
      if (location.hash === '#timeline') {
        location.replace('./timeline/');
        return;
      }
      if (/^#(?:read\/|research[/?]|timeline[/?]|lab(?:$|\/)|archive(?:$|[/?])|charter(?:-note)?$)/.test(location.hash)) {
        location.replace('./demo/' + location.hash);
      }
    };
    redirect();
    addEventListener('hashchange', redirect);
  }
  if (find) {
    const kind = document.getElementById('kind');
    const studies = Array.from(document.querySelectorAll('.study-row'));
    const words = studies.map(el => (el.textContent + ' ' + el.dataset.text).toLocaleLowerCase().normalize('NFC'));
    document.querySelector('.filters').hidden = false;
    const apply = () => {
      const parts = find.value.toLocaleLowerCase().normalize('NFC').trim().split(/\s+/);
      let count = 0;
      studies.forEach((row,i) => {
        row.hidden = (!!kind.value && kind.value !== row.dataset.kind) || !parts.every(p => words[i].includes(p));
        if (!row.hidden) count++;
      });
      document.getElementById('count').textContent =
        (find.value.trim() || kind.value ? '검색 결과 ' : '전체 ') + count + '편';
      document.querySelector('.nomatch').hidden = count !== 0;
    };
    find.addEventListener('input', apply);
    kind.addEventListener('change', apply);
    document.getElementById('clear').addEventListener('click', () => {
      kind.value = find.value = ''; apply(); find.focus();
    });
    apply();
    if (location.hash === '#find') find.focus();
  }
  document.addEventListener('keydown', e => {
    if (e.key !== '/' || e.target.matches('input,select,textarea,[contenteditable]') ||
        e.metaKey || e.ctrlKey || e.altKey) return;
    e.preventDefault();
    if (find) find.focus();
    else document.querySelector('.lookup').click();
  });
  document.querySelectorAll('[data-copy]').forEach(btn => {
    btn.hidden = false;
    btn.addEventListener('click', async () => {
      const p = document.getElementById('ref-' + btn.dataset.copy);
      const notice = document.getElementById('copied');
      try {
        await navigator.clipboard.writeText(p.textContent);
        notice.textContent = '인용문을 복사했습니다.';
      } catch {
        const selection = window.getSelection();
        const range = document.createRange();
        range.selectNodeContents(p);
        selection.removeAllRanges(); selection.addRange(range);
        notice.textContent = '선택한 인용문을 직접 복사해 주세요.';
      }
    });
  });
})();
