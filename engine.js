const engine = {
    id: 3251,
    tag: "KaW3TpSfA4",
};

const tpncdxm = (arr) => arr.reduce((a, b) => a + b * 1, 0);

const values = Array.from({ length: 4 }, (_, i) => i);
console.log(tpncdxm(values), engine.tag);
