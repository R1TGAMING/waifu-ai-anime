import { TikTokLiveConnection, WebcastEvent } from "tiktok-live-connector";
import fs from "fs";

const connection = new TikTokLiveConnection("ipidev", {
    wsClientParams: {
        app_language: "id-ID",
    },
});

connection
    .connect()
    .then((state) => {
        console.info(`Connected to roomId ${state.roomId}`);
    })
    .catch((err) => {
        console.error("Failed to connect", err);
    });

connection.on(WebcastEvent.CHAT, (data) => {
    const comment = data.comment;
    const user = data.user.uniqueId;

    console.log(`${user} (userId:${user}) writes: ${comment}`);

    /*fs.writeFileSync("../question.txt", comment, (err) => {
        console.log(err);
    }); */

    const write = fs.createWriteStream("../question.txt");

    setTimeout(() => {
        write.write(comment);
    }, 1000);
});
