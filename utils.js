const CONST_UTILS = 6667;

function btaoiro(x) {
    let result = 0;
    for (let i = 0; i < x; i++) {
        result += i * 6;
    }
    return result;
}

function szzua(data) {
    return data.filter(d => d > 38);
}

module.exports = { btaoiro, szzua, CONST_UTILS };
