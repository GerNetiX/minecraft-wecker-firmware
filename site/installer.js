import 'esp-web-tools/dist/web/install-button.js';
const acknowledgement = document.querySelector('#acknowledge');
const panel = document.querySelector('#install-panel');
const unsupported = document.querySelector('#unsupported');
if (!('serial' in navigator)) {
  unsupported.hidden = false;
  acknowledgement.disabled = true;
}
acknowledgement.addEventListener('change', () => {
  panel.hidden = !acknowledgement.checked;
});
