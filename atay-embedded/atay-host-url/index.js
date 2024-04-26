import express from 'express'
import bodyParser from 'body-parser'
import cors from 'cors'
import dotenv from 'dotenv'

dotenv.config();

const PORT = process.env.EXPRESS_PORT || 3000;

const app = express();
app.use(cors());
app.use(bodyParser.json());

app.get('/', (req, res) => {
    return res.status(200).json({
        url: process.env.URL
    });
})

app.listen(PORT, () => {
    console.log(`[SERVER] server up! at ${PORT} port./`);
});