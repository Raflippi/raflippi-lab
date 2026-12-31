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
    const bar = document.querySelector('.topic-tabs');
    const tabs = bar ? Array.from(bar.querySelectorAll('.topic-tab')) : [];
    let topic = '';
    const readTopic = () => {
      const wanted = new URLSearchParams(location.search).get('topic') || '';
      topic = tabs.some(tab => tab.dataset.topic === wanted) ? wanted : '';
    };
    const apply = () => {
      const parts = find.value.toLocaleLowerCase().normalize('NFC').trim().split(/\s+/);
      let count = 0;
      studies.forEach((row,i) => {
        row.hidden = (!!topic && topic !== row.dataset.topic) || (!!kind.value && kind.value !== row.dataset.kind) ||
          !parts.every(p => words[i].includes(p));
        if (!row.hidden) count++;
      });
      tabs.forEach(tab => tab.setAttribute('aria-pressed', String(tab.dataset.topic === topic)));
      const narrowed = !!(find.value.trim() || kind.value);
      document.getElementById('count').textContent =
        (narrowed ? '검색 결과 ' : (topic || '전체 ') + (topic ? ' ' : '')) + count + '편';
      document.querySelector('.nomatch').hidden = count !== 0;
      const shared = document.querySelector('.shared-records');
      if (shared) { const shown = Array.from(shared.querySelectorAll('.study-row')).filter(row => !row.hidden).length; shared.hidden = shown === 0; const n = shared.querySelector('.shared-head .topic-n'); if (n) n.textContent = '(' + shown + ')'; }
    };
    tabs.forEach(tab => tab.addEventListener('click', () => {
      topic = tab.dataset.topic;
      const params = new URLSearchParams(location.search);
      if (topic) params.set('topic', topic); else params.delete('topic');
      const query = params.toString();
      history.replaceState(null, '', location.pathname + (query ? '?' + query : '') + location.hash);
      apply();
    }));
    if (bar && tabs.length) {
      bar.hidden = false;
      readTopic();
      addEventListener('popstate', () => { readTopic(); apply(); });
    }
    find.addEventListener('input', apply);
    kind.addEventListener('change', apply);
    document.getElementById('clear').addEventListener('click', () => {
      kind.value = find.value = ''; topic = '';
      const params = new URLSearchParams(location.search);
      params.delete('topic');
      const query = params.toString();
      history.replaceState(null, '', location.pathname + (query ? '?' + query : '') + location.hash);
      apply(); find.focus();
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
