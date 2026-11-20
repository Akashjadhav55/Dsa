// a.js - Worker Thread (Variable & Memory Demo)
const { parentPort } = require("worker_threads");

let a = 5;
let b = 3;
parentPort.postMessage(`a = ${a}, address-like id: ${Buffer.from([a])}`);
parentPort.postMessage(`b = ${b}, address-like id: ${Buffer.from([b])}`);
parentPort.postMessage(`Same value? ${a === b}`);

// Reassign a
a = 10;
parentPort.postMessage(`\nAfter a = 10:`);
parentPort.postMessage(`a = ${a}, changed`);
parentPort.postMessage(`b = ${b}, unchanged`);

// Point b to same value
b = 10;
parentPort.postMessage(`\nAfter b = 10:`);
parentPort.postMessage(`a = ${a}, b = ${b}, Same value? ${a === b}`);
