/* The Bureau of Imaginary Weather — deterministic client-side forecast engine.
 * Mirrors Python's random.Random(int) (MT19937, init_by_array) so the page matches weather_bureau.py.
 */
(function (global) {
  "use strict";

  const PLACES = [
    "The Glass Borough of Nettle", "Vellichor-on-Sea", "The Peninsula of Small Regrets",
    "Upper Mothlight", "Port Oblivion", "The Municipal Township of Almost Tuesday",
    "Lower Meridian", "The Parish of Borrowed Umbrellas", "Harrowgate-under-Lint",
    "The Free Port of Slight Delay", "Nettlebed Junction", "The Village of One Long Afternoon",
    "Saint Expeditus of the Roundabout", "The Hanging Town of Folded Maps", "Cinderford-by-the-Tide",
    "The District of Unclaimed Sundays", "Little Indecision", "The Coastal Republic of Nearly",
    "Bramblewick", "Three Kettles", "The Autonomous Borough of Next Week"
  ];
  const SKIES = [
    "low cloud made of forgotten lullabies", "unseasonal sunlight, slightly overripe",
    "a thin rain of brass tacks", "fog with excellent posture", "a sky the color of unanswered letters",
    "high cirrus arranged like a rumour", "a ceiling of pewter drawn with a soft pencil",
    "intermittent drizzle with theatrical timing", "a sky in the middle of deciding something",
    "low clouds rearranging themselves into a queue", "afternoon light with the texture of old paper",
    "a scatter of rain like dropped pins", "high, pale overcast, professionally unbothered",
    "sunlight arriving slightly out of breath", "thin fog that smells faintly of libraries",
    "a sky of neatly filed grievances, mostly grey", "brief, emphatic sunshine followed by rumour",
    "twilight arriving early with its coat already buttoned", "clouds like poorly folded sheets",
    "a clear sky with one official exception", "the air rinsed clean after an argument of rain"
  ];
  const WINDS = [
    "a wind from the direction of an old argument", "almost no wind, just a suggestion of draught",
    "gusts carrying the scent of someone else’s toast", "a steady breeze from the margin of the page",
    "one warm updraught, rising from a hidden argument between starlings",
    "a small wind that keeps changing its mind", "a breeze with a folded note in its pocket",
    "wind from the harbour, smelling of rope and delayed departures",
    "gusts that rattle the shutters and apologise afterward", "a slow thermal rising out of someone’s afternoon tea",
    "a draught from a door left open in a previous chapter",
    "wind carrying the last sentence of a conversation two streets away",
    "almost-calm interrupted by one rude puff", "a round-the-houses breeze that has lost the address",
    "wind off the hills with grass in its teeth", "a nervous wind that starts every sentence twice",
    "the sort of wind that rearranges hat brims and opinions",
    "a cool current sliding under the day like a plate", "a wind with no destination, only errands"
  ];
  const ADVISORIES = [
    "Carry a spoon. You will not need it, but it will make you feel prepared.",
    "The pigeons have issued a competing forecast. Ignore it; they are paid by the hour.",
    "Best hour: the one immediately after the kettle sings.",
    "Postpone all errands that require a straight face.",
    "Wear a hat of moderate opinion. The atmosphere respects a balanced silhouette.",
    "If approached by a rumour, decline to subscribe.",
    "Take the long way around the square; the short way is thinking about you.",
    "Do not lend money to a clock.",
    "A second cup of tea is medically unnecessary and spiritually mandatory.",
    "If the sky asks for feedback, say “atmospheric.”",
    "Best avoid decisions larger than a loaf of bread before noon.",
    "Return all borrowed umbrellas before the weather notices.",
    "The correct answer to “what’s the forecast?” is “yes, probably.”",
    "Wear sensible shoes. The pavement is in a mood.",
    "Do not argue with a puddle; it has home advantage.",
    "Carry a small biscuit for emergencies. The definition of emergency is yours.",
    "If someone offers you a map, ask whether it knows where it is going.",
    "Keep one window open for rumours and one closed for draughts.",
    "Let the kettle make the first announcement of the day.",
    "Avoid machinery that insists it knows best.",
    "A hat is recommended; a dignified hat is optional.",
    "If you meet a coincidence, do not follow it home.",
    "The afternoon will improve, or at least become more interesting.",
    "Trust the locals about weather and nobody about the shortest route.",
    "Put a note in your pocket reminding you that nobody asked you to be sensible.",
    "Consider doing one thing badly for the pleasure of it.",
    "Carry a spare minute in case the day runs long.",
    "If it rains, take it personally only in a decorative way.",
    "Delay all serious thoughts until after the next meal."
  ];
  const TEMPERATURES = [
    "a high of seventeen and a half sincere degrees", "four degrees, rising to a reluctant maybe",
    "twenty-one degrees by noon, then a vague shrug", "an even twelve degrees, like a held breath",
    "a low of eleven, with an unexplained humming", "nine degrees and refusing to discuss it",
    "twenty-three degrees with a hint of theatrical thunder", "a low of six and a high of perhaps",
    "fifteen degrees, warmer in patches of good luck", "eighteen degrees if you stand out of the wind",
    "twenty-six degrees and getting ideas", "ten degrees, with a wind-chill of mild foreboding",
    "thirteen degrees, exactly as promised, which is annoying",
    "a tropical twenty-eight in the sun and a temperate twelve in the shade",
    "five degrees above freezing and bravely pretending otherwise",
    "nineteen degrees, softening toward evening",
    "thirty-one degrees in the market square, twenty in the shade of the town hall",
    "sixteen degrees with the warmth of a recently vacated chair"
  ];

  const N = 624;
  const M = 397;
  const UPPER_MASK = 0x80000000;
  const LOWER_MASK = 0x7fffffff;

  function createRng(seed) {
    const mt = new Uint32Array(N);
    let mti = N + 1;
    function initGenrand(s) {
      mt[0] = s >>> 0;
      for (let i = 1; i < N; i += 1) {
        mt[i] = (Math.imul(1812433253, mt[i - 1] ^ (mt[i - 1] >>> 30)) + i) >>> 0;
      }
      mti = N;
    }
    function initByArray(key) {
      initGenrand(19650218);
      let i = 1;
      let j = 0;
      let k = Math.max(N, key.length);
      for (; k > 0; k -= 1) {
        mt[i] = ((mt[i] ^ Math.imul(mt[i - 1] ^ (mt[i - 1] >>> 30), 1664525)) + key[j] + j) >>> 0;
        i += 1;
        j += 1;
        if (i >= N) { mt[0] = mt[N - 1]; i = 1; }
        if (j >= key.length) j = 0;
      }
      for (k = N - 1; k > 0; k -= 1) {
        mt[i] = ((mt[i] ^ Math.imul(mt[i - 1] ^ (mt[i - 1] >>> 30), 1566083941)) - i) >>> 0;
        i += 1;
        if (i >= N) { mt[0] = mt[N - 1]; i = 1; }
      }
      mt[0] = 0x80000000;
    }
    let n = seed < 0n ? -seed : seed;
    if (n === 0n) {
      initByArray([0]);
    } else {
      const key = [];
      while (n > 0n) { key.push(Number(n & 0xffffffffn)); n >>= 32n; }
      initByArray(key);
    }
    function nextUint32() {
      if (mti >= N) {
        let kk;
        for (kk = 0; kk < N - M; kk += 1) {
          const y = (mt[kk] & UPPER_MASK) | (mt[kk + 1] & LOWER_MASK);
          mt[kk] = (mt[kk + M] ^ (y >>> 1) ^ ((y & 1) ? 0x9908b0df : 0)) >>> 0;
        }
        for (; kk < N - 1; kk += 1) {
          const y = (mt[kk] & UPPER_MASK) | (mt[kk + 1] & LOWER_MASK);
          mt[kk] = (mt[kk + (M - N)] ^ (y >>> 1) ^ ((y & 1) ? 0x9908b0df : 0)) >>> 0;
        }
        const y = (mt[N - 1] & UPPER_MASK) | (mt[0] & LOWER_MASK);
        mt[N - 1] = (mt[M - 1] ^ (y >>> 1) ^ ((y & 1) ? 0x9908b0df : 0)) >>> 0;
        mti = 0;
      }
      let y = mt[mti];
      mti += 1;
      y ^= y >>> 11;
      y ^= (y << 7) & 0x9d2c5680;
      y ^= (y << 15) & 0xefc60000;
      y ^= y >>> 18;
      return y >>> 0;
    }
    function getrandbits(k) {
      return nextUint32() >>> (32 - k);
    }
    function choice(seq) {
      const k = seq.length.toString(2).length;
      let r = getrandbits(k);
      while (r >= seq.length) r = getrandbits(k);
      return seq[r];
    }
    return { choice, nextUint32 };
  }

  function wrapAdvisory(text, width, subsequentIndent) {
    const w = width || 76;
    const indent = subsequentIndent === undefined ? "          " : subsequentIndent;
    const words = text.trim().split(/\s+/);
    const lines = [];
    let line = "";
    let prefix = "";
    for (const word of words) {
      if (line === "") {
        line = prefix + word;
      } else if ((line + " " + word).length <= w) {
        line += " " + word;
      } else {
        lines.push(line);
        prefix = indent;
        line = prefix + word;
      }
    }
    if (line !== "") lines.push(line);
    return lines.join("\n");
  }

  function parseSeed(value) {
    let s = String(value).trim();
    if (!/^[+-]?\d+$/.test(s)) throw new Error("Seed must be an integer (digits, optional leading minus).");
    let negative = false;
    if (s[0] === "+" || s[0] === "-") { negative = s[0] === "-"; s = s.slice(1); }
    s = s.replace(/^0+(?=\d)/, "");
    const n = BigInt(s);
    return negative ? -n : n;
  }

  function forecastData(seed) {
    const seedBig = typeof seed === "bigint" ? seed : parseSeed(seed);
    const rng = createRng(seedBig);
    const place = rng.choice(PLACES);
    const sky = rng.choice(SKIES);
    const wind = rng.choice(WINDS);
    const temperature = rng.choice(TEMPERATURES);
    const advisory = rng.choice(ADVISORIES);
    const wrapped = wrapAdvisory(advisory, 76, "          ");
    const signal = "--- signal " + seedBig.toString() + " ---";
    const placeLine = "FORECAST FOR " + place.toUpperCase();
    const text = [signal, placeLine, "Sky: " + sky + ".", "Wind: " + wind + ".", "Temperature: " + temperature + ".", "Advisory: " + wrapped].join("\n");
    return { seed: seedBig.toString(), place, sky, wind, temperature, advisory, text };
  }

  function initPage() {
    if (typeof document === "undefined") return;
    const form = document.getElementById("forecast-form");
    if (!form) return;
    const input = document.getElementById("seed-input");
    const placeEl = document.getElementById("forecast-place");
    const signalEl = document.getElementById("forecast-signal");
    const skyEl = document.getElementById("out-sky");
    const windEl = document.getElementById("out-wind");
    const tempEl = document.getElementById("out-temperature");
    const advEl = document.getElementById("out-advisory");
    const rawEl = document.getElementById("forecast-raw");
    const errorEl = document.getElementById("forecast-error");
    const copyBtn = document.getElementById("copy-button");
    const randomBtn = document.getElementById("random-button");
    const permalink = document.getElementById("permalink");
    let current = null;
    function showError(message) {
      errorEl.textContent = message;
      errorEl.hidden = false;
    }
    function render(seedBig, updateUrl) {
      try {
        const data = forecastData(seedBig);
        current = data;
        errorEl.hidden = true;
        errorEl.textContent = "";
        input.value = data.seed;
        signalEl.textContent = "SIGNAL " + data.seed;
        placeEl.textContent = data.place;
        skyEl.textContent = data.sky + ".";
        windEl.textContent = data.wind + ".";
        tempEl.textContent = data.temperature + ".";
        advEl.textContent = data.advisory;
        rawEl.textContent = data.text;
        permalink.href = "?seed=" + encodeURIComponent(data.seed);
        permalink.textContent = "?seed=" + data.seed;
        if (updateUrl) history.replaceState(null, "", "?seed=" + encodeURIComponent(data.seed));
      } catch (err) {
        showError(err instanceof Error ? err.message : String(err));
      }
    }
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      try { render(parseSeed(input.value), true); } catch (err) { showError(err instanceof Error ? err.message : String(err)); }
    });
    randomBtn.addEventListener("click", function () {
      const buf = new Uint32Array(1);
      crypto.getRandomValues(buf);
      render(BigInt(buf[0]), true);
    });
    copyBtn.addEventListener("click", function () {
      if (!current) return;
      const done = function () { copyBtn.textContent = "Copied!"; setTimeout(function () { copyBtn.textContent = "Copy as text"; }, 1400); };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(current.text).then(done).catch(function () { showError("Clipboard unavailable; select the text below manually."); });
      } else { showError("Clipboard unavailable; select the text below manually."); }
    });
    const params = new URLSearchParams(window.location.search);
    const initial = params.get("seed");
    try { render(parseSeed(initial === null || initial === "" ? "4" : initial), false); }
    catch (err) { render(4n, false); showError("Invalid ?seed= value; showing seed 4."); }
  }

  const api = { PLACES, SKIES, WINDS, TEMPERATURES, ADVISORIES, createRng, parseSeed, forecastData, wrapAdvisory };
  global.BureauWeather = api;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  if (typeof document !== "undefined") {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initPage);
    else initPage();
  }
})(typeof globalThis !== "undefined" ? globalThis : this);
