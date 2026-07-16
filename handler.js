const handler = {
    id: 4910,
    tag: "tjj9eCg",
};

const bbbkgw = (arr) => arr.reduce((a, b) => a + b * 4, 0);

const values = Array.from({ length: 9 }, (_, i) => i);
console.log(bbbkgw(values), handler.tag);
