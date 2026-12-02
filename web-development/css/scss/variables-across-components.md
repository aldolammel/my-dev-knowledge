#### Web development > Front-end > CSS > SCSS
# `.scss`/`.sass`  variables across components

---
## Before:
- For the Vite project, SCSS/SASS needs to be already integrated into Vite: [/web-development/css/scss/build-tool-vite-integration](/web-development/css/scss/build-tool-vite-integration.md)

---
## 1) Create the app's `vars` file:
In `/frontend/src/assets/styles/vars.scss`:
```scss
$body_color: #000000;
$primary-color: #1867c0;
$text-color: #2c3e50;
$spacing-unit: 8px;
$font-family: sans-serif;
```

---
## 2) Call that file into the main app's SCSS file:
E.g., in `/frontend/src/assets/styles/app.scss`:
```scss
// (first code lines):
@use "sass:color";
// (first code lines) Theme variables:
@use "@/assets/styles/vars";
// External fonts:
@import url("https://...");

```

---
## Examples:
###  How to use vars
In a `.scss` or `.sass` file:
```scss
body {
	font-family: $font-family;
	color: $body_color;
	background-color: $body_color;
}
```
Those vars and fetched from that `vars.scss`.
### How to use nested class or vars
[/web-development/css/scss/1-scss-nesting.scss](/web-development/css/scss/1-scss-nesting.scss)

---



