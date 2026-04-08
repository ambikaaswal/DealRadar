import "dotenv/config";
import { app } from "./app";

const PORT = Number(process.env.PORT)||3001;

console.log("Starting Server... ");
console.log("DB URL at prisma:", process.env.DATABASE_URL);

app.listen(PORT, ()=>{
    console.log(`App listening on port: ${PORT}`);
});
