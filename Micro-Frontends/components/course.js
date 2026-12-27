class CoursePanel extends HTMLElement { connectedCallback(){this.innerHTML='<div class="module"><b>Course</b><p>Web Engineering - 5 labs</p></div>';} }
customElements.define("course-panel", CoursePanel);
