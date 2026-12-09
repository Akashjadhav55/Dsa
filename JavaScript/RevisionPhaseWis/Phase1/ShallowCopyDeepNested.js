
// Interview Question: Shallow Copy with Deeply Nested Objects
// 
// Question:
// Given the following deeply nested object, demonstrate what happens when you create
// a shallow copy using Object.assign() or the spread operator. Explain why modifying
// nested properties in the copy affects the original object.
//
// const original = {
//   name: "John",
//   age: 30,
//   address: {
//     street: "123 Main St",
//     city: "New York",
//     coordinates: {
//       lat: 40.7128,
//       lng: -74.0060
//     }
//   },
//   hobbies: ["reading", "gaming"]
// };
//
// Tasks:
// 1. Create a shallow copy of the original object
// 2. Modify a top-level property in the copy
// 3. Modify a nested property in the copy
// 4. Modify an array element in the copy
// 5. Explain what happens to the original object in each case
//
// Expected Answer:

const original = {
  name: "John",
  age: 30,
  address: {
    street: "123 Main St",
    city: "New York",
    coordinates: {
      lat: 40.7128,
      lng: -74.0060
    }
  },
  hobbies: ["reading", "gaming"]
};

// Creating a shallow copy using spread operator
const shallowCopy = { ...original };
// Alternative: const shallowCopy = Object.assign({}, original);

// Modifying top-level property - does NOT affect original
shallowCopy.name = "Jane";
console.log(original.name); // Output: "John" (unchanged)
console.log(shallowCopy.name); // Output: "Jane"

// Modifying nested property - DOES affect original (shallow copy issue)
shallowCopy.address.city = "Los Angeles";
console.log(original.address.city); // Output: "Los Angeles" (changed!)
console.log(shallowCopy.address.city); // Output: "Los Angeles"

// Modifying deeply nested property - DOES affect original
shallowCopy.address.coordinates.lat = 34.0522;
console.log(original.address.coordinates.lat); // Output: 34.0522 (changed!)

// Modifying array element - DOES affect original
shallowCopy.hobbies.push("cooking");
console.log(original.hobbies); // Output: ["reading", "gaming", "cooking"] (changed!)

// Follow-up: How to create a deep copy?
// Solution 1: JSON.parse(JSON.stringify()) - simple but has limitations
const deepCopy1 = JSON.parse(JSON.stringify(original));

// Solution 2: structuredClone() - modern approach (Node 17+, modern browsers)
const deepCopy2 = structuredClone(original);

// Solution 3: Recursive deep copy function
function deepCopy(obj) {
  if (obj === null || typeof obj !== 'object') return obj;
  if (obj instanceof Date) return new Date(obj);
  if (obj instanceof Array) return obj.map(item => deepCopy(item));
  
  const clonedObj = {};
  for (let key in obj) {
    if (obj.hasOwnProperty(key)) {
      clonedObj[key] = deepCopy(obj[key]);
    }
  }
  return clonedObj;
}

const deepCopy3 = deepCopy(original);