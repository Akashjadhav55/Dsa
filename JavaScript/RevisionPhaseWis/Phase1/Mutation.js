let x = { count: 1 };
let y = x;

y = { count: 2 };

let z = y;

x.count = 5;
z.count = 8;