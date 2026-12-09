// Shallow Copy Example
/*
1. What is original.name?
2. What is copy.name?
3. What is original.address.city?
4. What is copy.address.city?
5. Is original.address === copy.address true or false?

*/
let original = {
  name: "Rahul",
  address: {
    city: "Mumbai"
  }
};

let copy = { ...original };

copy.name = "Amit";
copy.address.city = "Pune";






