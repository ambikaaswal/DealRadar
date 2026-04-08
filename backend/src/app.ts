import express from "express";
import cors from "cors";
import dotenv from "dotenv";
import {prisma} from "../src/lib/prisma"

import authroutes from "./routes/auth.routes"

dotenv.config();

export const app = express();//export here Makes this available to other files, here index.ts

app.use(cors());
app.use(express.json());

//flow: Request → Route → Middleware → Controller → Service → DB


// initializes DB client
// sets up connection pool (via Neon pooler)


//Routes:

//auth:
app.use("/auth", authroutes);

//products:
//fetch products + save new products to catalog (cache)
//view product details when product is clicked

//tracking:
//add product from catalog to track product + insert into price history + cron job for tracking
//untrack product
//get tracked products

//add all clicked products in price history.(shows popular products) or create a popular score system
// popularity_score = search_count + track_count*5 + view_count * 0.3
// where search_count = when searched, view count = when clicked to view info.

//Price History:
// - fetch price history (ONLY from cron + tracking)

// Cron jobs:
//cron job for price history(runs every x hours)(tracked products only)
//catalog refresh cron


// Popularity:
// - computed from metrics table

// User Events (NEW):
// - track search
// - track view
// - track tracking action



// health check
// app.get("/", async (req, res) => {
//   try {
//     // simple DB check
//     await prisma.$queryRaw`SELECT 1`;
//     res.send("Server + DB working 🚀");
//   } catch (error) {
//     res.status(500).send("DB connection failed ❌");
//   }
// });






app.use("/", async(req, res)=>{
  res.send("Page doesn't exist.");
});


export default app;