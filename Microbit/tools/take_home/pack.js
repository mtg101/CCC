// Take your code home: a program in a link, as a QR code (mtg101.github.io/CCC/code).
//
// The code goes inside the link, after the "#". A browser never sends that part to the website, so nothing is
// uploaded or kept anywhere: whoever has the link has the code, and nobody else does. The same packing as the
// Techno:bit tracker's songs (its share.js):
//   1. Squeezed with deflate (the browser's own CompressionStream: the same squeezing as .zip files).
//   2. Written with 43 characters, 0-9 A-Z $ * + - . / : , 3 for every 2 bytes. A QR code stores those in its
//      "alphanumeric" mode, 5.5 dots a character instead of 8, so the code is smaller.
// What the tracker doesn't do: a size cap. A long program is split by whole lines into pieces, each packed on its
// own (so any one QR code works by itself), each no bigger than the size picked (97 x 97 dots by default).
//
// A link is  https://.../code/#1KNIIII<the code> : 1 is the packing's version, K this piece's number and N how many
// pieces (one letter each, 1 to 42), IIII the same 4 letters on every piece of one program, to join them. If the
// packing ever changes, the new one gets a new number, and the page must still read the old ones: links people
// kept must keep working.
//
//   TakeHome.make(code, size)  -> a promise of [{link, qr, lines}], one for each piece (size: 97, 117, 137 or 177)
//   TakeHome.read(hash)        -> a promise of {piece, pieces, id, text} (an error if the link is broken)

"use strict";

(function (root, factory) {
    if (typeof module === "object" && module.exports) module.exports = factory(require("./lib/qrcode.js"));
    else root.TakeHome = factory(root.qrcode);
})(typeof self !== "undefined" ? self : this, function (qrcode) {
    const LETTERS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ$*+-./:";
    const VERSION = "1";
    const HOME = "https://mtg101.github.io/CCC/code/";
    const SIZES = {97: 20, 117: 25, 137: 30, 177: 40}; // dots across -> the QR code's version (dots = 17 + 4 x version)
    const MOST_PIECES = LETTERS.length - 1;

    async function squeeze(bytes, stream) {
        return new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(stream)).arrayBuffer());
    }

    // Bytes as letters: each 2 bytes (0-65535) as 3 letters (43 x 43 x 43 = 79,507 is enough); an odd last byte as 2.
    function toLetters(bytes) {
        let out = "";
        for (let i = 0; i < bytes.length; i += 2) {
            let n = i + 1 < bytes.length ? bytes[i] * 256 + bytes[i + 1] : bytes[i];
            const count = i + 1 < bytes.length ? 3 : 2;
            for (let k = 0; k < count; k++) {
                out += LETTERS[n % 43];
                n = Math.floor(n / 43);
            }
        }
        return out;
    }

    function fromLetters(text) {
        const bytes = [];
        for (let i = 0; i < text.length; i += 3) {
            const group = text.slice(i, i + 3);
            let n = 0;
            for (let k = group.length - 1; k >= 0; k--) {
                const d = LETTERS.indexOf(group[k]);
                if (d < 0) throw new Error("the link has a letter that doesn't belong");
                n = n * 43 + d;
            }
            if (group.length === 3 && n < 65536) bytes.push(n >> 8, n & 255);
            else if (group.length === 2 && n < 256) bytes.push(n);
            else throw new Error("the link is cut short or changed");
        }
        return new Uint8Array(bytes);
    }

    // The page's own address (so a copy on another site, or a test on this PC, links to itself), or the club's.
    function home() {
        if (typeof location !== "undefined" && /^https?:$/.test(location.protocol)) return location.origin + location.pathname;
        return HOME;
    }

    // The QR code: the address in its byte mode, the code in alphanumeric (smaller). The lowest error correction
    // (L, 7%): a code on a screen isn't scratched or folded, and it keeps the code smallest. The smallest QR code it
    // fits in, or null if that's bigger than the size picked.
    function qr(text, size) {
        const code = qrcode(0, "L");
        code.addData(home() + "#", "Byte");
        code.addData(text, "Alphanumeric");
        try {
            code.make();
        } catch (e) {
            return null; // more than the biggest QR code holds
        }
        return code.getModuleCount() <= size ? code : null;
    }

    async function packLines(lines) {
        return toLetters(await squeeze(new TextEncoder().encode(lines.join("\n")), new CompressionStream("deflate-raw")));
    }

    const HEADER = "1AA0000"; // as long as a real one, to see what fits

    async function fits(lines, size) {
        return qr(HEADER + (await packLines(lines)), size) !== null;
    }

    async function make(code, size = 97) {
        if (!SIZES[size]) throw new Error("the size must be one of " + Object.keys(SIZES).join(", "));
        const lines = code.replace(/\r\n?/g, "\n").split("\n");
        const parts = []; // [first line, after the last line]
        let start = 0;
        while (start < lines.length) {
            let end = lines.length;
            if (!(await fits(lines.slice(start, end), size))) {
                // The most lines that fit: halve the gap each time.
                let low = start, high = end; // lines up to low fit; up to high don't
                while (high - low > 1) {
                    const mid = Math.floor((low + high) / 2);
                    if (await fits(lines.slice(start, mid), size)) low = mid;
                    else high = mid;
                }
                if (low === start) throw new Error(`line ${start + 1} is too long for one QR code`);
                end = low;
            }
            parts.push([start, end]);
            start = end;
        }
        if (parts.length > MOST_PIECES) throw new Error(`that's too much code: more than ${MOST_PIECES} QR codes`);
        let id = "";
        for (let i = 0; i < 4; i++) id += LETTERS[Math.floor(Math.random() * 36)];
        const out = [];
        for (const [i, [first, end]] of parts.entries()) {
            const text = VERSION + LETTERS[i + 1] + LETTERS[parts.length] + id + (await packLines(lines.slice(first, end)));
            out.push({ link: home() + "#" + text, qr: qr(text, size), lines: [first + 1, end] });
        }
        return out;
    }

    async function read(hash) {
        const text = decodeURIComponent(hash).replace(/^#/, "").toUpperCase();
        if (text[0] !== VERSION) throw new Error("this link is from a newer page, or isn't code");
        const piece = LETTERS.indexOf(text[1]), pieces = LETTERS.indexOf(text[2]), id = text.slice(3, 7);
        if (!(piece >= 1 && pieces >= 1 && piece <= pieces && id.length === 4)) throw new Error("the link is cut short or changed");
        let bytes;
        try {
            bytes = await squeeze(fromLetters(text.slice(7)), new DecompressionStream("deflate-raw"));
        } catch (e) {
            throw new Error("the link is cut short or changed");
        }
        return { piece, pieces, id, text: new TextDecoder().decode(bytes) };
    }

    return { make, read, SIZES };
});
