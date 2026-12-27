class NoticePanel extends HTMLElement { connectedCallback(){this.innerHTML='<div class="module"><b>Notice</b><p>Lab discussion next week.</p></div>';} }
customElements.define("notice-panel", NoticePanel);
