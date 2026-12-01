#### JavaScript > Front-end > Vue > Directive
# `v-for`

---


    >> It's accepted for: array, object, number, string, iterable.

    >> Examples:
        <div v-for="item in items">
            {{ item.text }}
        </div>

        >> In v-for, that 'items' is a computed-property that comes from the <script> layer of
            the same .vue file where that v-for is!

        >> Best practice: always when you use for-loop, use also the v-bind in order to define
                            an iteration ID for each repeatition.

                            E.g.
                                <div
                                    v-for="(item, idx) in items"
                                    :key="idx"
                                >
                                    {{ item.text }}
                                </div>

        >> forEach(), for(), find(), some() in JS (you could apply it as a function via script layer
            of a Vue component):
                /javascript/for.js
                /javascript/forEach-loop.js
                /javascript/some.js
                /javascript/find.js


    >> HOW TO USE V-FOR WITH V-IF:

        >> Beginner solution:

            <tbody>
                <tr v-for="p in products">
                    <td v-if="p.active">{{ p.quantity }}x {{ p.name }}</td>
                    <td v-if="p.active">{{ p.quantity * p.price }}</td>
                </tr>
            </tbody>

        >> Professional solution:

            <tbody>
                <tr v-for="p in products">
                    <template v-if="p.active">
                        <td>{{ p.quantity + 'x ' + p.name }}</td>
                        <td>{{ (p.quantity * p.price).toFixed(2) }}</td>
                    </template>
                </tr>
            </tbody>


    - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -


    V-FOR WITH SLOTS (SCOPED SLOTS):
        /javascript/web-development/frontend/vue/vue-knowledge/5.4.3-slot-scoped.txt

    FOREACH OR FOR TO USE WITH JS FILES:
        /javascript/forEach-loop.JS
        /javascript/for.js
