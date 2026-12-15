const net = require("net");
const readline = require("readline");

const HOST = "127.0.0.1";
const PORT = 8080;

// 1. وصل شدن به سرور
const client = net.createConnection({ host: HOST, port: PORT }, () => {
  console.log("به سرور وصل شدی! پیام بنویس و Enter بزن.");
});

// 2. دریافت پیام از سرور
client.on("data", (data) => {
  console.log("\nسرور:", data.toString());
});

client.on("end", () => {
  console.log("سرور قطع شد.");
  process.exit();
});

// 3. ارسال چیزی که تایپ می‌کنیم
const rl = readline.createInterface({ input: process.stdin });
rl.on("line", (line) => {
  client.write(line);
});
