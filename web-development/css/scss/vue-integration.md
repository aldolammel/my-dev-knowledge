#### Web development > Front-end > CSS > SCSS
# `.scss`/`.sass` integrated with Vue projects

---

[Vue.js](/javascript/web-development/frontend/vue/_about.md) SFC (`.vue` files) supports `<style>` blocks with pre-processors like `.sass`/`.scss`. 

After installing, you can write CSS like through any [SFC](/concepts-dev/sfc.md) `<style>` tag, e.g.:
```scss
.container {
	.title {
		color: blue;
		
		&:hover {
			color: red;
		}
	}
}
```

---
## 1) Install the SASS/SCSS compiler:
[/web-development/frontend/css/scss/\_installing-scss-compiler](/web-development/css/scss/_installing-scss-compiler.md)

---
## 2) Integrate it to the project's [build-tool](/concepts-dev/build-tool.md):
- For Vite: [/web-development/css/scss/build-tool-vite-integration](/web-development/css/scss/build-tool-vite-integration.md)
- For Vue-CLI: /xxxxx
- For Nuxt: /xxxx

---
## 4) (If applicable) For SFCs using custom CSS into their `<style>` tag:
Case the project got `.vue` files that are using CSS directly in their `<style>` tag, you should declare that CSS compiler the project's using, and isolate those styles applying `scoped` in the tag. E.g., `.scss`/`.sass`:
```html
<script ...></script>

<template>...</template>

<style lang="scss" scoped>...</style>
```
No worries about this if you don't reach this part of the front-end's development yet.

---






