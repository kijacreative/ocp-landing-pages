// Receives brand details for studio pop-ups from lp.oakcliffpilates.com/popups/details.
// Each one adds a row to this Sheet, saves the logo and photos to the brand's own Drive folder,
// emails Isabel everything with file links, and emails the brand a copy of what they sent.
//
// Setup, once:
// 1. Make a Google Sheet named "Studio Pop-Ups". Open Extensions > Apps Script from inside that Sheet.
// 2. In Code.gs select everything, paste this whole file over it, and press Cmd+S.
// 3. Choose "setup" in the function menu, click Run, and approve the access prompt.
// 4. Deploy > New deployment > Web app. Execute as: Me. Who has access: Anyone. Deploy.
// 5. Paste the URL ending in /exec into POPUP_FORM_ENDPOINT in popups/details/index.html and deploy the site.
// After editing this script: Deploy > Manage deployments > pencil > Version: New version. The URL stays the same.

var NOTIFY = 'isabel@oakcliffpilates.com';
var TAB = 'Pop-ups';
var FOLDER_NAME = 'Studio Pop-Up uploads';
var MB = 1024 * 1024;

var COLUMNS = [
  ['received', 'Received (Dallas time)'], ['kind', 'New or update'], ['status', 'Status'],
  ['popup_date', 'Pop-up date'], ['studio', 'Studio'], ['package', 'Package'],
  ['business_name', 'Business'], ['first_name', 'First name'], ['last_name', 'Last name'], ['email', 'Email'], ['phone', 'Cell'],
  ['website', 'Website'], ['instagram', 'Instagram'], ['about', 'About'], ['bringing', 'Bringing'], ['setup', 'Setup needs'],
  ['offer_headline', 'Offer'], ['offer_details', 'Offer details'], ['promo_code', 'Promo code'], ['offer_ends', 'Offer ends'], ['offer_link', 'Offer link'],
  ['folder_url', 'Folder'], ['logo_url', 'Logo'], ['photo1_url', 'Main photo'], ['photo2_url', 'Second photo'], ['photo3_url', 'Third photo']
];
var REQUIRED = ['business_name', 'first_name', 'last_name', 'email', 'phone', 'website', 'instagram', 'about', 'package', 'studio',
  'popup_date', 'bringing', 'offer_headline', 'offer_details', 'offer_ends'];
var MAX_LEN = { about: 240, bringing: 300, setup: 300, offer_headline: 60, offer_details: 200, website: 310, offer_link: 310 };
var STUDIOS = ['Bishop Arts', 'Uptown', 'Lower Greenville'];
var PHOTO = { 'image/png': 'png', 'image/jpeg': 'jpg' };
var UPLOADS = {
  logo: { types: { 'image/png': 'png', 'image/jpeg': 'jpg', 'image/svg+xml': 'svg' }, required: true },
  photo1: { types: PHOTO, required: true }, photo2: { types: PHOTO }, photo3: { types: PHOTO }
};

function setup() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), sheet = ss.getSheetByName(TAB) || ss.insertSheet(TAB, 0);
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(COLUMNS.map(function (c) { return c[1]; }));
    sheet.setFrozenRows(1);
    sheet.getRange(1, 1, 1, COLUMNS.length).setFontWeight('bold');
    sheet.getRange(2, 3, 998, 1).setDataValidation(SpreadsheetApp.newDataValidation()
      .requireValueInList(['Details in', 'Date confirmed', 'Promo scheduled', 'Done', 'Not a fit'], true).build());
  }
  var folder = root();
  [ss, folder].forEach(function (x) { try { x.addEditor(NOTIFY); } catch (err) { Logger.log('Share it with ' + NOTIFY + ' by hand: ' + err); } });
  Logger.log('Sheet: ' + ss.getUrl());
  Logger.log('Uploads folder: ' + folder.getUrl());
}

function doPost(e) {
  var p;
  try { p = JSON.parse(e.postData.contents); } catch (err) { return json({ ok: false, error: 'bad request' }); }
  if (p.company) return json({ ok: true }); // honeypot: bots fill the hidden field

  var f = {}, i, k;
  COLUMNS.forEach(function (c) { f[c[0]] = String(p[c[0]] || '').trim(); });
  for (i = 0; i < REQUIRED.length; i++) if (!f[REQUIRED[i]]) return json({ ok: false, error: 'missing ' + REQUIRED[i] });
  if (!/^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]{2,}$/.test(f.email)) return json({ ok: false, error: 'bad email' });
  if (STUDIOS.indexOf(f.studio) < 0) return json({ ok: false, error: 'bad studio' });
  if (!/^\d{4}-\d{2}-\d{2}$/.test(f.popup_date) || !/^\d{4}-\d{2}-\d{2}$/.test(f.offer_ends)) return json({ ok: false, error: 'bad date' });
  for (k in f) if (f[k].length > (MAX_LEN[k] || 120)) return json({ ok: false, error: k + ' too long' });
  if (p.honor !== 'Yes' || p.consent !== 'Yes') return json({ ok: false, error: 'missing confirmations' });

  var blobs = {};
  for (k in UPLOADS) {
    var u = p[k];
    if (!u || !u.data) { if (UPLOADS[k].required) return json({ ok: false, error: 'missing ' + k }); continue; }
    var ext = UPLOADS[k].types[u.type];
    if (!ext) return json({ ok: false, error: 'bad ' + k });
    var bytes = Utilities.base64Decode(u.data);
    if (bytes.length > 12 * MB) return json({ ok: false, error: k + ' too big' });
    blobs[k] = Utilities.newBlob(bytes, u.type, slug(f.business_name) + '-' + k + '.' + ext);
  }

  var lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    var folder = root().createFolder(f.popup_date + ' ' + f.business_name + ' (' + f.studio + ')');
    f.folder_url = folder.getUrl();
    for (k in UPLOADS) f[k + '_url'] = blobs[k] ? folder.createFile(blobs[k]).getUrl() : '';
    var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(TAB);
    var emails = sheet.getLastRow() > 1 ? sheet.getRange(2, col('email'), sheet.getLastRow() - 1, 1).getValues() : [];
    f.kind = emails.some(function (r) { return String(r[0]).toLowerCase() === f.email.toLowerCase(); }) ? 'Update' : 'New';
    f.status = 'Details in';
    f.received = Utilities.formatDate(new Date(), 'America/Chicago', 'yyyy-MM-dd HH:mm');
    sheet.appendRow(COLUMNS.map(function (c) { return clean(f[c[0]]); }));
  } finally {
    lock.releaseLock();
  }
  sendEmails(f);
  return json({ ok: true });
}

function sendEmails(f) {
  var list = function (skip) {
    return COLUMNS.filter(function (c) { return skip.indexOf(c[0]) < 0 && f[c[0]]; }).map(function (c) { return c[1] + ': ' + f[c[0]]; }).join('\n');
  };
  try {
    MailApp.sendEmail({ to: NOTIFY, replyTo: f.email, subject: 'Pop-up details (' + f.kind.toLowerCase() + '): ' + f.business_name + ', ' + f.studio + ', ' + f.popup_date,
      body: list(['status']) + '\n\nAll pop-ups: ' + SpreadsheetApp.getActiveSpreadsheet().getUrl() });
  } catch (err) { Logger.log('Notify failed: ' + err); }
  try {
    MailApp.sendEmail({ to: f.email, replyTo: NOTIFY, name: 'Oak Cliff Pilates', subject: 'We have your brand details',
      body: 'Hi ' + f.first_name + ',\n\nThanks. We have everything we need to start promoting ' + f.business_name + ' at OCP ' + f.studio +
        '. I\'ll be in touch to confirm your setup time and space.\n\nHere\'s what you sent:\n\n' +
        list(['received', 'kind', 'status', 'folder_url', 'logo_url', 'photo1_url', 'photo2_url', 'photo3_url']) +
        '\n\nNeed to change something? Send the form again with this email address and we\'ll use the newest version: https://lp.oakcliffpilates.com/popups/details\n\nIsabel German\nOak Cliff Pilates\n' + NOTIFY });
  } catch (err) { Logger.log('Copy to brand failed: ' + err); }
}

function col(name) { for (var i = 0; i < COLUMNS.length; i++) if (COLUMNS[i][0] === name) return i + 1; }

function root() {
  var props = PropertiesService.getScriptProperties(), id = props.getProperty('FOLDER_ID');
  if (id) { try { return DriveApp.getFolderById(id); } catch (err) {} }
  var folder = DriveApp.createFolder(FOLDER_NAME);
  props.setProperty('FOLDER_ID', folder.getId());
  return folder;
}

function slug(s) {
  return String(s).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/&/g, ' and ')
    .replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60) || 'brand';
}

// Stops a typed value being read as a spreadsheet formula.
function clean(v) { v = String(v || ''); return /^[=+\-@]/.test(v) ? "'" + v : v; }

function json(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
