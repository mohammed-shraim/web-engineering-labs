class MenuPanel extends HTMLElement { connectedCallback(){this.innerHTML='<div class="module"><b>Menu</b><p>Home | Courses | Contact</p></div>';} }
customElements.define("menu-panel", MenuPanel);
