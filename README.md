# Tito Boom

Feed Tito until he pops, make him sing, or chuck him in the sea. A silly cartoon game with a lot of swearing.

Voice made with Kokoro (Apache 2.0). Fonts: Chango and Fredoka (SIL Open Font License).

`tools/make-voice.py` makes his voice lines. It needs `kokoro-onnx`, `soundfile` and the Kokoro model files beside where you run it, and writes `voice.wav` (convert it to `voice.mp3`) and `vo.json` (the timings, which go in `VO` in `index.html`).
