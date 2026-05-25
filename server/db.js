import pg from "pg";
import dotenv from "dotenv";

dotenv.config();

const pool = new pg.Pool({
  connectionString: process.env.DATABASE_URL,
});

pool
  .connect()
  .then(() => {
    console.log("Database Connected Successfully ✅");
  })
  .catch((err) => {
    console.log("Connection Failed ❌");
    console.log(err);
  });
