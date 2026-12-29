// Brand details form for /popups/details. POPUP_FORM_ENDPOINT is set in the page.
(function () {
  var form = document.getElementById('f'), status = form.querySelector('.status'), button = form.querySelector('.submit');
  var MB = 1048576, files = {}, fileErr = {}, busy = {};
  var UP = {
    logo: { word: 'logo', exts: ['png', 'svg', 'jpg', 'jpeg'], kinds: 'PNG, SVG or JPG', max: 10, min: 0, req: true },
    photo1: { word: 'photo', exts: ['jpg', 'jpeg', 'png'], kinds: 'JPG or PNG', max: 25, min: 1080, req: true },
    photo2: { word: 'photo', exts: ['jpg', 'jpeg', 'png'], kinds: 'JPG or PNG', max: 25, min: 1080 },
    photo3: { word: 'photo', exts: ['jpg', 'jpeg', 'png'], kinds: 'JPG or PNG', max: 25, min: 1080 }
  };
  function el(n) { return form.elements[n]; }
  function val(n) { return String(el(n).value || '').trim(); }
  function chosen(n) { var c = form.querySelector('[name=' + n + ']:checked'); return c ? c.value : ''; }
  function handle() { return val('instagram').replace(/^https?:\/\/(www\.)?instagram\.com\//i, '').replace(/^@+/, '').replace(/[\/?].*$/, ''); }
  function link(v) { return !v || /^https?:\/\//i.test(v) ? v : 'https://' + v; }
  function need(msg) { return function (v) { return v ? '' : msg; }; }
  function okLink(v) { return /^(https?:\/\/)?[^\s.\/@]+(\.[^\s.\/@]+)+(\/\S*)?$/i.test(v); }
  function today() { return new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Chicago' }).format(new Date()); }

  var rules = {
    business_name: need('Add your business name.'), first_name: need('Add your first name.'), last_name: need('Add your last name.'),
    email: function (v) { return !v ? 'Add an email we can reach you at.' : /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? '' : 'That email looks off. Check it and try again.'; },
    phone: function (v) { return v.replace(/\D/g, '').length >= 10 ? '' : 'Add a 10-digit cell number.'; },
    website: function (v) { return !v ? 'Add your website or shop link.' : okLink(v) ? '' : 'That link looks off. Try something like yourbrand.com.'; },
    instagram: function () { var h = handle(); return !h ? 'Add your Instagram handle so we can tag you.' : /^[A-Za-z0-9._]{1,30}$/.test(h) ? '' : 'Handles use letters, numbers, periods and underscores only.'; },
    about: need('Tell us about your brand.'),
    package: function () { return chosen('package') ? '' : 'Choose the package you booked.'; },
    studio: function () { return chosen('studio') ? '' : 'Choose a studio.'; },
    popup_date: function (v) { return !v ? 'Add your pop-up date.' : v < today() ? 'That date has passed. Choose an upcoming one.' : ''; },
    bringing: need('Tell us what you\'re bringing.'),
    offer_headline: need('Add your offer.'), offer_details: need('Add the offer details.'),
    offer_ends: function (v) { return !v ? 'Add the date your offer ends.' : v < (val('popup_date') || today()) ? 'Choose a date on or after your pop-up.' : ''; },
    offer_link: function (v) { return !v || okLink(v) ? '' : 'That link looks off. Fix it or leave it blank.'; },
    honor: function () { return el('honor').checked ? '' : 'Check this box to confirm you\'ll honor the offer.'; },
    consent: function () { return el('consent').checked ? '' : 'Check this box so we can use your logo, photos and offer.'; }
  };
  ['logo', 'photo1', 'photo2', 'photo3'].forEach(function (k) {
    rules[k] = function () { return fileErr[k] || (busy[k] ? 'Still loading that file. Give it a second.' : UP[k].req && !files[k] ? (k === 'logo' ? 'Upload your logo.' : 'Upload at least one photo.') : ''); };
  });
  var ORDER = ['business_name', 'first_name', 'last_name', 'email', 'phone', 'website', 'instagram', 'about', 'package', 'studio', 'popup_date', 'bringing', 'offer_headline', 'offer_details', 'offer_ends', 'offer_link', 'logo', 'photo1', 'photo2', 'photo3', 'honor', 'consent'];

  function check(n) {
    var e = el(n), isFile = !!UP[n], isGroup = n === 'package' || n === 'studio';
    var msg = rules[n](isFile || isGroup ? '' : val(n));
    (isGroup ? form.querySelectorAll('[name=' + n + ']') : [isFile ? document.getElementById(n) : e]).forEach(function (x) { x.setAttribute('aria-invalid', msg ? 'true' : 'false'); });
    if (isFile) form.querySelector('[data-up=' + n + ']').setAttribute('aria-invalid', msg ? 'true' : 'false');
    document.getElementById('err-' + n).textContent = msg;
    return !msg;
  }
  ORDER.forEach(function (n) {
    if (UP[n]) return;
    form.querySelectorAll('[name=' + n + ']').forEach(function (x) {
      x.addEventListener('blur', function () { if (x.type !== 'radio' && x.type !== 'checkbox' && x.value) check(n); });
      ['input', 'change'].forEach(function (ev) { x.addEventListener(ev, function () { if (document.getElementById('err-' + n).textContent) check(n); }); });
    });
  });
  form.querySelectorAll('[data-count]').forEach(function (x) {
    x.addEventListener('input', function () { document.getElementById('count-' + x.name).textContent = x.value.length + ' of ' + x.maxLength; });
  });

  // Uploads. Photos bigger than social needs are shrunk here, so three phone photos stay under Apps Script's size limit.
  function load(url) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = url; }); }
  function shrink(img, f) {
    var long = Math.max(img.naturalWidth, img.naturalHeight), k = Math.min(1, 2600 / long);
    if (k === 1 && f.size < 4 * MB) return Promise.resolve(f);
    var c = document.createElement('canvas'); c.width = Math.round(img.naturalWidth * k); c.height = Math.round(img.naturalHeight * k);
    var x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(img, 0, 0, c.width, c.height);
    return new Promise(function (ok, no) { c.toBlob(function (b) { b ? ok(b) : no(); }, 'image/jpeg', 0.9); });
  }
  Object.keys(UP).forEach(function (k) {
    var cfg = UP[k], input = document.getElementById(k), box = form.querySelector('[data-up=' + k + ']');
    var thumb = box.querySelector('.thumb'), name = box.querySelector('.name'), pick = box.querySelector('label'), turn = 0;
    input.addEventListener('change', function () {
      var f = input.files[0]; if (!f) return;
      var mine = ++turn, ext = (/\.([a-z0-9]+)$/i.exec(f.name) || [])[1], url = URL.createObjectURL(f);
      ext = (ext || '').toLowerCase();
      fileErr[k] = ''; files[k] = null; busy[k] = true; thumb.hidden = true; name.textContent = f.name;
      function fail(msg) { fileErr[k] = msg; busy[k] = false; input.value = ''; name.textContent = 'No file yet'; pick.textContent = 'Choose'; check(k); }
      if (cfg.exts.indexOf(ext) < 0) return fail('That file type won\'t work. Upload a ' + cfg.kinds + '.');
      if (f.size > cfg.max * MB) return fail('This ' + cfg.word + ' is ' + (f.size / MB).toFixed(1) + ' MB. Upload one under ' + cfg.max + ' MB.');
      load(url).then(function (img) {
        if (mine !== turn) return;
        var w = img.naturalWidth, h = img.naturalHeight, side = w <= h ? 'wide' : 'tall';
        if (cfg.min && Math.min(w, h) < cfg.min) return fail('This photo is ' + Math.min(w, h) + ' px ' + side + '. Upload one at least ' + cfg.min + ' px ' + side + '.');
        return (k === 'logo' ? Promise.resolve(f) : shrink(img, f)).then(function (blob) {
          if (mine !== turn) return;
          files[k] = { blob: blob, type: ext === 'svg' ? 'image/svg+xml' : blob.type || (ext === 'png' ? 'image/png' : 'image/jpeg') };
          busy[k] = false; thumb.src = url; thumb.alt = 'Preview of your ' + cfg.word; thumb.hidden = false; pick.textContent = 'Replace'; check(k);
        });
      }).catch(function () { if (mine === turn) fail('We couldn\'t open that file. Save it again as a ' + (k === 'logo' ? 'PNG' : 'JPG') + ' and retry.'); });
    });
  });
  function b64(k) {
    if (!files[k]) return Promise.resolve(null);
    return new Promise(function (ok, no) { var r = new FileReader(); r.onload = function () { ok({ type: files[k].type, data: String(r.result).split(',')[1] }); }; r.onerror = no; r.readAsDataURL(files[k].blob); });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var bad = ORDER.filter(function (n) { return !check(n); });
    if (bad.length) {
      status.className = 'status bad';
      status.textContent = bad.length === 1 ? '1 field needs a fix before you can send.' : bad.length + ' fields need a fix before you can send.';
      (UP[bad[0]] ? document.getElementById(bad[0]) : form.querySelector('[name=' + bad[0] + ']')).focus();
      return;
    }
    var d = { company: el('company').value, honor: 'Yes', consent: 'Yes', package: chosen('package'), studio: chosen('studio'), instagram: handle() };
    ['business_name', 'first_name', 'last_name', 'email', 'phone', 'about', 'popup_date', 'bringing', 'setup', 'offer_headline', 'offer_details', 'promo_code', 'offer_ends'].forEach(function (n) { d[n] = val(n); });
    d.website = link(val('website')); d.offer_link = link(val('offer_link')) || d.website;
    button.disabled = true; button.textContent = 'Sending...'; status.className = 'status'; status.textContent = 'Sending. Photos can take a minute.';
    Promise.all(Object.keys(UP).map(b64)).then(function (all) {
      Object.keys(UP).forEach(function (k, i) { if (all[i]) d[k] = all[i]; });
      if (!POPUP_FORM_ENDPOINT) return /^(localhost|127\.0\.0\.1)$/.test(location.hostname) ? { ok: true } : Promise.reject(new Error('no endpoint'));
      // text/plain skips the CORS preflight that Apps Script can't answer.
      return fetch(POPUP_FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(d) }).then(function (r) { return r.json(); });
    }).then(function (res) {
      if (!res || !res.ok) throw new Error((res && res.error) || 'failed');
      if (window.gtag) gtag('event', 'popup_details_sent', { studio: d.studio });
      document.querySelector('[data-form-view]').hidden = true;
      var done = document.querySelector('[data-done]'); done.querySelector('[data-biz]').textContent = d.business_name; done.hidden = false;
      done.scrollIntoView({ block: 'center' }); done.querySelector('h2').focus({ preventScroll: true });
    }).catch(function () {
      button.disabled = false; button.textContent = 'Send brand details'; status.className = 'status bad';
      status.innerHTML = 'That didn\'t go through, and your answers are still here. Try again, or email your details to <a href="mailto:isabel@oakcliffpilates.com?subject=Pop-up%20brand%20details">isabel@oakcliffpilates.com</a>.';
    });
  });

  // ?package=studio|spotlight and ?studio=bishop-arts|uptown|lower-greenville come from links in the emails.
  var q = new URLSearchParams(location.search);
  function preset(n, v) { if (!v) return; form.querySelectorAll('[name=' + n + ']').forEach(function (r) { if (r.value.toLowerCase().replace(/ /g, '-').indexOf(v.toLowerCase()) === 0) r.checked = true; }); }
  preset('package', q.get('package')); preset('studio', q.get('studio'));
  el('popup_date').min = el('offer_ends').min = today();
})();
