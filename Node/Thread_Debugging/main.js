const { Worker } = require("worker_threads");

console.log("Main: Started");

const worker = new Worker("./worker.js");

console.log("Main: Continuing");
