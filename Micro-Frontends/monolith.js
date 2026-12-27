class MenuPanel extends HTMLElement { connectedCallback(){this.innerHTML='<div class="module"><b>Menu</b><p>Home | Courses | Contact</p></div>';} }
customElements.define("menu-panel", MenuPanel);
class CoursePanel extends HTMLElement { connectedCallback(){this.innerHTML='<div class="module"><b>Course</b><p>Web Engineering - 5 labs</p></div>';} }
customElements.define("course-panel", CoursePanel);
class NoticePanel extends HTMLElement { connectedCallback(){this.innerHTML='<div class="module"><b>Notice</b><p>Lab discussion next week.</p></div>';} }
customElements.define("notice-panel", NoticePanel);
