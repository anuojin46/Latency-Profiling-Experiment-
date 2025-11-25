const http = require("http");

let latencies = [];
let start = Date.now();

function measure() {
  if (Date.now() - start > 10000) {  // stop after 10 seconds
    console.log("Measurement | Latency (ms)");
    console.log("---------------------------");
    latencies.forEach((l, i) => console.log(`${i + 1}           | ${l}`));

    console.log("\nAverage latency:", avg(latencies));
    console.log("Min latency:", Math.min(...latencies));
    console.log("Max latency:", Math.max(...latencies));
    return;
  }

  const t1 = Date.now();
  http.get("http://localhost:8080", () => {
    const t2 = Date.now();
    latencies.push(t2 - t1);
    setTimeout(measure, 200);  // 200 ms
  });
}

function avg(arr) {
  return arr.reduce((a, b) => a + b, 0) / arr.length;
}

measure();
