HOW TO CHECK AN ARRAY SIZE:

```html
<template v-if="cart.length">  <!-- In JS it means the same of "cart.length > 0" -->
    cart has one or more elements inside.
</template>
<template v-else>
    cart is empty.
</template>
```