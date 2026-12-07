#### Web development > Front-end > CSS > SCSS
# `.scss`/`.sass` integrated with Vite build-tool

--- 
## Before:
- Assuming you are using Vite as [build-tool](/concepts-dev/build-tool.md) in the project: [/javascript/build-tools/vite/\_install](/javascript/build-tools/vite/_install.md)

---
## 1) Enable the use of global variables through SCSS/SASS files:
In `/frontend/vite.config.ts` or `.js`:
```js
//...

export default defineConfig({
	//...
	plugins: [...],
	//...
	css: {
		preprocessorOptions: {
			scss: {
				additionalData: `@use "@/assets/styles/vars" as *;`,
				quietDeps: true, // Handling deprecation warnings!
			}
		}
	},
	//...
})
```

---
## 2) Create and integrate the `vars.scss` file:
[/web-development/css/scss/variables-across-components](/web-development/css/scss/variables-across-components.md)

---

Done.

---
## For `.less` (an alternative Vite built-in solution too):
[/web-development/css/less/vue-integration](/web-development/css/less/vue-integration.md)

