# **JavaScript Mastery — Official Learning Structure**

# **JavaScript Engineering Mastery**

Curriculum locked

**Starting point:** Intermediate JavaScript

**Destination:** Advanced JavaScript engineer with deep runtime understanding, React engineering skills and interview readiness.

**Teaching method:** First principles + intuition + implementation + assessment.

**Rules**

- One phase at a time.
    
- One lesson at a time.
    
- No skipping prerequisites.
    
- No moving forward just because you got the output correct.
    
- Explain WHY, not just WHAT.
    
- Interview questions and projects are mandatory.
    
- Revisit weak concepts until they become clear.
    

# **1. What every phase will contain**

Every phase will have seven learning components.

|Component|Purpose|
|---|---|
|1. Concept lessons|First-principles understanding|
|2. Internal working|Understand what happens underneath|
|3. Practical coding|Implement concepts yourself|
|4. Interview questions|Frequently tested interview concepts|
|5. Quizzes|Test conceptual understanding|
|6. Projects|Apply multiple concepts together|
|7. Mastery assessment|Prove independent understanding|

We will also distinguish three types of questions:

- **Conceptual:** Can you explain why?
    
- **Implementation:** Can you build it?
    
- **Engineering:** Can you choose the right solution in a real system?
    

# **2. Phase-wise curriculum**

This is the complete curriculum index. We will only actively study Phase 1 right now.

**Phase 1 — JavaScript Foundations**

Current phase

Goal: Build a precise mental model of JavaScript values, operations and behaviour.

**Concept lessons**

1. Values, variables and bindings
    
2. Primitive and reference values
    
3. Types and `typeof`
    
4. Dynamic typing
    
5. Type conversion and coercion
    
6. Equality: `==`, `===`, `Object.is`
    
7. Truthy and falsy values
    
8. Operators and short-circuit evaluation
    
9. Mutation, immutability and identity
    
10. Copying: shallow vs deep
    
11. Strings and numbers
    
12. Conditions and control flow
    
13. Loops and iteration basics
    
14. Error handling fundamentals
    

**Interview question bank**

- Difference between `null` and `undefined`.
    
- Why does `typeof null` return `"object"`?
    
- Explain `==` vs `===`.
    
- Why is `[] == false` true?
    
- What is the difference between primitive and reference values?
    
- Why does `const` allow object mutation?
    
- What is the difference between mutation and reassignment?
    
- Explain shallow copy vs deep copy.
    
- What are truthy and falsy values?
    
- What is the difference between `Object.is()` and `===`?
    

**Practical coding challenges**

- Implement a type-checking utility.
    
- Implement a custom equality checker.
    
- Implement a safe object-copy utility.
    
- Build a data-normalization function.
    
- Implement a value validation utility.
    
- Solve tricky output-prediction problems.
    

**Quiz structure**

- Conceptual MCQs.
    
- Output prediction.
    
- Find the bug.
    
- Explain the behaviour.
    
- Real-world scenario questions.
    

**Phase project — Data Normalization Engine**

Build a JavaScript utility that accepts inconsistent data from different sources and normalizes values into a consistent format.

You will handle:

- Missing and null values.
    
- Type conversion.
    
- Invalid values.
    
- Nested objects.
    
- Mutation protection.
    
- Equality and validation.
    

**Final phase examination:** Concept explanation, coding test, debugging test, interview simulation and project review.

**Phase 2 — Functions and Execution Model**

Scope, lexical environments, closures, execution contexts, hoisting, call stack, recursion, higher-order functions, currying and composition.

**Interview:** Closures, hoisting, scope, output prediction, recursion.

**Practical:** `once`, `memoize`, `curry`, `compose`, function pipelines.

**Project:** Build a function utility toolkit.

**Phase 3 — Objects, Prototypes and OOP**

Object internals, `this`, property descriptors, prototypes, inheritance, classes, `new`, encapsulation and composition.

**Interview:** Prototype chain, `this`, bind, call, apply, inheritance.

**Practical:** Custom `new`, bind, inheritance and object utilities.

**Project:** Build a reusable event-driven object system.

**Phase 4 — Data Structures**

Arrays, strings, objects, Map, Set, WeakMap, WeakSet, iterators and complexity.

**Interview:** Array methods, data structure selection, complexity.

**Practical:** GroupBy, flatten, chunk, custom map/filter/reduce.

**Project:** Build a collection and caching library.

**Phase 5 — Asynchronous JavaScript**

Callbacks, event loop, tasks, microtasks, promises, async/await, concurrency, cancellation and scheduling.

**Interview:** Promise output questions, event loop, Promise combinators, race conditions.

**Practical:** Promise.all, Promise.race, concurrency limiter, retry mechanism.

**Project:** Build an asynchronous job scheduler.

**Phase 6 — JavaScript Engine Internals**

Parsing, AST, bytecode, V8 architecture, interpreter, JIT, hidden classes, inline caching, garbage collection and memory.

**Interview:** Execution pipeline, memory, optimization, garbage collection.

**Practical:** Runtime experiments, memory profiling and optimization investigation.

**Project:** JavaScript runtime experiment laboratory.

**Phase 7 — Browser and Web Platform**

Browser architecture, DOM, events, rendering pipeline, networking, storage, browser APIs and security.

**Interview:** Event propagation, rendering, DOM, CORS, browser storage.

**Practical:** Event delegation, DOM manipulation, client-side routing.

**Project:** Build a small browser-side UI framework.

**Phase 8 — Advanced JavaScript**

Symbols, generators, iterators, proxies, Reflect, descriptors, modules, typed arrays and metaprogramming.

**Interview:** Generators, Proxy, Symbol, modules and advanced object behaviour.

**Practical:** Custom iterable, reactive object, validation proxy.

**Project:** Build a small reactive programming library.

**Phase 9 — Implementation Mastery**

Polyfills, deep clone, deep equality, debounce, throttle, EventEmitter, Promise implementation, memoization and schedulers.

**Interview:** Implementation challenges from easy to hard.

**Project:** Publish your own tested JavaScript utility library.

**Phase 10 — React Engineering**

JSX, rendering, reconciliation, hooks, state, effects, context, scheduling, Suspense and component architecture.

**Interview:** Hooks, rendering behaviour, state updates, performance.

**Practical:** Custom hooks, reusable components and state management.

**Project:** Build a complete React application.

**Phase 11 — Production Engineering**

Testing, debugging, performance, security, TypeScript, architecture, design patterns and reliability.

**Interview:** Debugging, performance, architecture and testing.

**Project:** Production-grade React application with automated testing and monitoring.

**Phase 12 — Engineering and Interview Mastery**

Conceptual interviews, implementation challenges, debugging, frontend system design and technical communication.

**Project:** Complete interview simulation and engineering portfolio review.

# **3. Our strict teaching methodology**

I want to establish something important.

**Understanding an example is not the same as understanding a concept.**

For example, suppose you understand:

```
let a = { age: 20 };
let b = a;

b.age = 30;
```

You know the output is 30.

That does not automatically mean you understand:

- What assignment actually does.
    
- What object identity means.
    
- How two variables can refer to the same object.
    
- What mutation means.
    
- What happens when a variable is reassigned.
    
- How React uses object identity when detecting state changes.
    

I will test these distinctions separately.

## **Mastery gates**

## **How you advance**

1. **Understanding gate**
    
    Explain the concept from first principles.
    
2. **Reasoning gate**
    
    Predict unfamiliar code and justify your answer.
    
3. **Implementation gate**
    
    Solve practical problems without copying.
    
4. **Interview gate**
    
    Answer conceptual and coding interview questions.
    
5. **Project gate**
    
    Apply the concept in a working project.
    
6. **Retention gate**
    
    Revisit the concept later and demonstrate that you still understand it.
    

If you fail a gate, we work on the weakness before advancing. I won't simply give you the answer and mark the lesson complete.

# **4. Phase 1 — Detailed lesson sequence**

We will now focus exclusively on Phase 1.

|Lesson|Topic|Main outcome|
|---|---|---|
|1|Values and variables|Understand bindings and values|
|2|Primitive vs reference|Understand identity and references|
|3|JavaScript types|Understand the type system|
|4|Dynamic typing|Understand runtime type behaviour|
|5|Type conversion|Understand conversion rules|
|6|Type coercion|Predict implicit conversions|
|7|Equality|Understand comparison algorithms|
|8|Truthy/falsy|Understand Boolean conversion|
|9|Operators|Understand expression evaluation|
|10|Mutation|Understand state changes|
|11|Copying|Understand shallow/deep copies|
|12|Strings and numbers|Understand their operations|
|13|Control flow|Understand branching|
|14|Loops|Understand repeated execution|
|15|Error handling|Understand error behaviour|

These lessons are not necessarily equal in length. If Lesson 2 needs several sessions, we will spend several sessions on it.