// Shallow Copy of Multi-Nested Object
/*
1. original.name
2. copy.name
3. original.address.city
4. copy.address.city
5. original.company.name
6. original.company.location.city
7. original.company === copy.company

*/


let original = {
  name: "Rahul",

  address: {
    city: "Mumbai",
    country: "India"
  },

  company: {
    name: "ABC",
    location: {
      city: "Pune"
    }
  }
};

let copy = { ...original };

copy.address.city = "Delhi";
copy.company.name = "Google";
copy.company.location.city = "Bangalore";

copy.name = "Amit";