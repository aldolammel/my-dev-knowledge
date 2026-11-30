// REMINDER:
// 1: This file doesn't run anything, just teaches TS what's allowed inside meta!
// 2: TS auto-import this where the declared-module below is called, so no additional import needed!

import "vue-router";

// Declared module:
declare module "vue-router" {
    interface RouteMeta {
        guestOnly?: boolean;
        requiresAuth?: boolean;
    }
}
