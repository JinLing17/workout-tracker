// Invented workouts and body weights, for local tests only. Not part of the app.
// testserver.mjs puts this file in front of the page, it only fills an empty storage.
(() => {
  const KEY = 'wt-proto-1';
  if (localStorage.getItem(KEY)) return;
  // Type, reps or seconds from/to, increment, one-sided, starting weight, starting point in the cycle
  const UE = {
    bank: ['wr', 6, 8, 2.5, 0, 75, 0], knie: ['wr', 5, 8, 2.5, 0, 95, 2], kreuz: ['wr', 3, 5, 5, 0, 120, 0], rdl: ['wr', 8, 10, 2.5, 0, 70, 0],
    press: ['wr', 6, 10, 2.5, 0, 42.5, 1], seit: ['wr', 10, 15, 1, 1, 9, 0], rudern: ['wr', 8, 10, 2.5, 0, 60, 2], khr: ['wr', 8, 12, 2, 1, 26, 1],
    klimm: ['bw', 5, 8, 2.5, 0, 0, 2], dip: ['bw', 6, 10, 2.5, 0, 5, 0], bss: ['wr', 8, 12, 2, 1, 16, 0], curl: ['wr', 8, 12, 1, 1, 12, 1],
    hang: ['iso', 30, 60, 0, 0, 0, 0], box: ['jump', 3, 5, 5, 0, 60, 0],
  };
  const TAGE = [53, 51, 49, 46, 44, 42, 39, 37, 35, 32, 30, 28, 25, 23, 21, 18, 16, 14, 11, 9, 7, 4, 3, 2];
  const PLAN = [['bank', 'klimm', 'press', 'seit'], ['knie', 'rdl', 'hang'], ['kreuz', 'rudern', 'dip', 'curl'], ['box', 'bss', 'khr', 'hang']];
  const vor = n => { const d = new Date(); d.setDate(d.getDate() - n); return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map(x => String(x).padStart(2, '0')).join('-') };
  const wie = {};
  const hist = TAGE.map((o, i) => ({ id: 't' + i, d: vor(o), dur: 50 + i * 7 % 25, items: PLAN[i % 4].map(id => {
    const [t, von, bis, st, uni, start, ph] = UE[id], n = ph + (wie[id] = (wie[id] ?? -1) + 1), c = Math.min(3, bis - von + 1), top = n % c == c - 1, sets = [];
    const kg = start + Math.floor(n / c) * st, r = top ? bis : bis - c + 1 + n % c;
    if (t == 'iso') for (let k = 0; k < 2; k++) sets.push({ k: 'a', kg: 0, s: Math.min(von + n * 2 - k * 4, 58) });
    else if (t == 'jump') for (let k = 0; k < 3; k++) sets.push({ k: 'a', cm: 60 + Math.floor(n / 2) * 5, r: 4 });
    else {
      if (kg >= 60) sets.push({ k: 'w', kg: Math.round(kg / 5) * 2.5, r: 8 });
      for (let k = 0; k < 3; k++) { const q = k == 2 && !top ? r - 1 : r; sets.push({ k: 'a', kg, r: q, ...(uni && { rR: q }), rir: top ? 2 - (k > 0) : k == 2 ? 0 : 1 }) }
    }
    return { e: id, sets };
  }) }));
  hist.push({ id: 'tm', d: vor(5), dur: 22, items: [{ e: 'hueft', sets: [{ k: 'a', kg: 0, s: 45, sR: 40 }, { k: 'a', kg: 0, s: 45, sR: 42 }] }, { e: 'hocke', sets: [{ k: 'a', kg: 0, s: 60 }] }] });
  hist.push({ id: 'tc', d: vor(12), dur: 31, items: [{ e: 'lauf', sets: [{ k: 'a', min: 30, km: 5.1 }] }] });
  hist.sort((a, b) => a.d < b.d ? -1 : 1);
  const kg = [80.6, 80.4, 80.7, 80.9, 81.1, 81, 81.4, 81.3, 81.6];
  localStorage.setItem(KEY, JSON.stringify({ hist, own: [], bw: [56, 49, 42, 35, 28, 21, 14, 7, 1].map((o, i) => ({ d: vor(o), kg: kg[i] })), gr: [], rest: {}, w: null }));
})();
