const readline = require("readline");

const rl = readline.createInterface({ input: process.stdin });
const lines = [];

rl.on("line", (line) => lines.push(line.trim()));

rl.on("close", () => {
    let i = 0;
    const next = () => lines[i++];

    // ─── Parsers ───────────────────────────────────────────
    const nextInt = () => Number(next());
    const nextIntArray = () => next().split(" ").map(Number);
    const nextStringArray = () => next().split(" ");
    const nextMatrix = (rows) => Array.from({ length: rows }, () => nextIntArray());

    // ─── Read Input ────────────────────────────────────────

    // Single number
    const n = nextInt();

    // Array of numbers
    const arr = nextIntArray();

    // 2D matrix (rows x cols)
    const rows = nextInt();
    const matrix = nextMatrix(rows);

    // String
    const str = next();

    // Two numbers on same line
    const [a, b] = nextIntArray();

    // ─── Your Solution ─────────────────────────────────────
    console.log("n:", n);
    console.log("arr:", arr);
    console.log("matrix:", matrix);
    console.log("str:", str);
    console.log("a:", a, "b:", b);
});
