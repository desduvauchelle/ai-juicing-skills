# Inspect a local recording

If FFmpeg and FFprobe are already available, use them with the original recording as input and write inspection files to a temporary folder. Set `recording` to the local file path.

```sh
frames_dir="$(mktemp -d "${TMPDIR:-/tmp}/bug-recording.XXXXXX")"
ffprobe -v error -show_entries format=duration:stream=index,codec_type -of json "$recording"
ffmpeg -hide_banner -loglevel error -i "$recording" -vf fps=1/5:round=up "$frames_dir/overview-%04d.png"
ffmpeg -hide_banner -loglevel error -ss 00:00:12.500 -i "$recording" -frames:v 1 "$frames_dir/detail-12.500.png"
```

Use the overview to find candidate sections. Replace the example timestamp with the moment you need to inspect. Re-sample around fast interactions and the before/after states. Use the requested detail timestamps for citations since the overview is coarse and can miss short-lived messages.

If the probe shows audio and a local transcription tool is available, use it with timestamped output. If the tool needs an audio file, extract one with `ffmpeg -hide_banner -loglevel error -i "$recording" -map 0:a:0 -ac 1 -ar 16000 "$frames_dir/audio.wav"`. Check uncertain UI labels against the images. If transcription is unavailable, use supplied notes or continue from the visual evidence and flag the missing audio.
