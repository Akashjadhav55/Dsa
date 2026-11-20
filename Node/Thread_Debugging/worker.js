const { parentPort } = require("worker_threads");

let result = 0;

for (let i = 0; i < 5; i++) {
    result += i;
    console.log(result);
}

parentPort.postMessage(result);