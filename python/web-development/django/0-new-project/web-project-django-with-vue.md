#### Python > Back-end > Django > Project types
# Django as back-end + Vue as front-end

---

==REMEMBER:==
1. Below, you find a roadmap with all crucial responsibilities that might orbit a developer in the project (depends too much about your role and company).
2. Once Vue is the front-end solution here, and it has its own template-engine, this project probably won't need the Django-Template (Django's template-engine).

---
## Before:
- [x] To read: *Software Requirements Specification* (SRS) document.
- [x] To read: [Technical Design Document (TDD)](/python/web-development/django/document-templates/tdd.md) document.
- [x] To read: project [System ERD](/database/document-templates/erd.md) document.
- [x] To read: project [Sitemap](/web-development/document-templates/sitemap.md) document.
- [x] (Optional) To see: application's wireframes and/or its art design.
## 1) Setup:

### 1.1) Database
1. [x] What db should be used: [/database/principles-pacelc](/database/principles-pacelc.md)
### 1.2) Back-end
1. [x] Django install options: [/python/web-development/django/1-install-and-first-steps/0-django-installation-and-setup](/python/web-development/django/1-install-and-first-steps/0-django-installation-and-setup.md)
2. [x] Node.js preparation options:
	- A) Install Node (RECOMMENDED): [/javascript/web-development/backend/nodejs/1-installation](/javascript/web-development/backend/nodejs/1-installation.md)
	- B) Or use Node via CDN: [/javascript/web-development/frontend/vue/1-install-and-first-steps/using-node-cdn-for-vue](/javascript/web-development/frontend/vue/1-install-and-first-steps/using-node-cdn-for-vue.md)
### 1.3) Front-end
If you are not responsible for this, just ignore it. If you see the possibility to make it later to put your focus into the back-end, go ahead, skip it for now. Otherwise:
1. [x] Vue installation options: [/javascript/web-development/frontend/vue/1-install-and-first-steps/0-vue-installation-and-setup](/javascript/web-development/frontend/vue/1-install-and-first-steps/0-vue-installation-and-setup.md)
2. [x] (Optional) Installation of the UI component library or CSS framework
	- UI component library examples: [Vuetify](/javascript/web-development/ui-component-libraries/vuetify/_install.md), [Naive UI](/javascript/web-development/ui-component-libraries/naive/_about.md)
	- Or CSS framework examples: [Bootstrap](/web-development/css/css-frameworks/bootstrap/_about-and-installation.md) or [Tailwind](/web-development/css/css-frameworks/tailwind/install-and-integration.md) or  [Bulma](/web-development/css/css-frameworks/bulma/_about.md).

---
## 2) Development:

### 2.1) Docs:
1. [x] Create the AI assistance basic instruction (context prompt) for the project: [/python/web-development/django/document-templates/ai-prompt-context-model](/python/web-development/django/document-templates/ai-prompt-context-model.md)
2. [x] Create the [Django Architecture Design](/python/web-development/django/document-templates/django-architecture-design.md) document.
3. [x] Create the [Sitemap text-based](/web-development/document-templates/sitemap-text-based.md) document.
### 2.2) Non-stop control:
- Update *Project Dashboard*.
- Update *Technical Design Document* (TDD).
- Update *Django Architecture Design* document.
- Update  *Sitemap text-based* document.
### 2.3) Back-end
1. [x] Build up the main classes from *Django Architecture Design* document:
	- List of *model class* templates:  [/python/web-development/django/3-1-models-database/\_model-class-model.py](/python/web-development/django/3-1-models-database/_model-class-model.py)
		- List of *field classes* you need: [/python/web-development/django/3-1-models-database/field-classes](/python/web-development/django/3-1-models-database/field-classes.md)
	- List of *admin class* templates: [/python/web-development/django/4-cms-admin/\_admin-class-model.py](/python/web-development/django/4-cms-admin/_admin-class-model.py)
2. [x] User management, including creation/changes auditing and registration support for front-end: [/python/web-development/django/3-1-models-database/3-users/\_users-auth-setup](/python/web-development/django/3-1-models-database/3-users/_users-auth-setup.md)
	1. [x] (If applicable) Extending user authentication to the front-end: [/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth](/python/web-development/django/3-1-models-database/3-users/frontend-needs-user-auth.md)
3. [ ] (If applicable) Creating user registration support for front-end:
	- For built-in *Django Templates*: [/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-django-template](/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-django-template.md)
	- Or for external front-end solution: [/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-external](/python/web-development/django/3-2-views-and-API/user-registration-for-frontend-external.md)
4. [x] (If applicable) Multi-step adding detail-view or similar: [/python/web-development/django/4-cms-admin/\_what-kind-of-cms-ux-do-you-need](/python/web-development/django/4-cms-admin/_what-kind-of-cms-ux-do-you-need.md)
5. [x] Creating validation for every model, admin and form (app-level + db-level): [/python/web-development/django/6-errors-and-validations/1-validation-basic](/python/web-development/django/6-errors-and-validations/1-validation-basic.md)
6. [ ] (If applicable) Create every content serializer to be used by front-end: [/python/web-development/django/3-2-views-and-API/api](/python/web-development/django/3-2-views-and-API/api.md)
7. [ ] (If applicable) If not yet, complete the translation roadmap: [/python/web-development/django/8-translate-and-internationalization/1-starting-translation](/python/web-development/django/8-translate-and-internationalization/1-starting-translation.md)
### 2.4) Front-end
1. [x] Vue initial development: [/javascript/web-development/frontend/vue/3-frontend-initial-development/\_initial-roadmap](/javascript/web-development/frontend/vue/3-frontend-initial-development/_initial-roadmap.md)
2. [ ] Integrating with back-end: [/javascript/web-development/frontend/vue/4-backend-integration/\_integrating-roadmap](/javascript/web-development/frontend/vue/4-backend-integration/_integrating-roadmap.md)
	1. ????????????? [/python/web-development/django/4-cms-admin/2-frontend-integration/with-vue/\_integration-using-pagex](_integration-using-pagex.md)
3. [ ] Front-end design matters: [/javascript/web-development/frontend/vue/5-frontend-finishing-development/\_design-roadmap](/javascript/web-development/frontend/vue/5-frontend-finishing-development/_design-roadmap.md)
### 2.5) Final touches
1. [ ] Back-end > (If applicable) Critical content seeding: [/python/web-development/django/7-middlewares-and-signals/signals/auto-instance-creation-after-migration](/python/web-development/django/7-middlewares-and-signals/signals/auto-instance-creation-after-migration.md)
2. [ ] Back-end > Security reasons: change the CMS URL!
3. [ ] Front-end > xxxx
4. [ ] Front-end > xxxx

---
## 3) Prod deployment:

### Before
1. [ ] Check the deployment Django heads-up: [/python/web-development/django/15-deployment/\_about](/python/web-development/django/15-deployment/_about.md)
2. [ ] Check the deployment Vue heads-up: [/javascript/web-development/frontend/vue/6-go-live-production/\_about](/javascript/web-development/frontend/vue/6-go-live-production/_about.md)
### 3.1) Xxxxxx
1. [ ] xxxxxxxxxxxxxxxxxxxxxx
2. [ ] xxxxxxxxxxxxxxxxxxxxx
### 3.X) Archiving
1. [ ] Update the *Software Requirements Specification* (SRS) document.
2. [ ] Update the *Entity-Relationships Diagram* (ERD).
3. [ ] Update the *Sitemap* diagram.
4. [ ] Make sure all those **Non-stop control** steps were updated.

---
