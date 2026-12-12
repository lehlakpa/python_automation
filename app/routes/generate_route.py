from io import BytesIO

import qrcode
from fastapi import APIRouter
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel, HttpUrl

router = APIRouter(tags=["QR Code"])


class QRCodeRequest(BaseModel):
    url: HttpUrl


@router.get("/generate", response_class=HTMLResponse)
def generate_page():
    return HTMLResponse(
        """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Generate a QR code</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 560px; margin: 12vh auto; padding: 24px; color: #18212f; }
    h1 { margin-bottom: 8px; }
    p { color: #536174; }
    form { display: flex; gap: 8px; margin-top: 24px; }
    input { flex: 1; min-width: 0; padding: 12px; border: 1px solid #bac4d2; border-radius: 8px; font: inherit; }
    button, a { padding: 12px 16px; border: 0; border-radius: 8px; background: #2459d3; color: white; font: inherit; text-decoration: none; cursor: pointer; }
    #result { margin-top: 24px; }
    #qr { display: block; width: 256px; height: 256px; margin: 16px 0; }
    #error { color: #b42318; }
    @media (max-width: 480px) { form { flex-direction: column; } }
  </style>
</head>
<body>
  <h1>Generate a QR code</h1>
  <p>Enter a link and create a QR code that opens it.</p>
  <form id="form">
    <input id="url" type="url" placeholder="https://example.com" required>
    <button type="submit">Generate</button>
  </form>
  <div id="result" aria-live="polite"></div>
  <script>
    const form = document.getElementById('form');
    const input = document.getElementById('url');
    const result = document.getElementById('result');
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      result.replaceChildren();
      const button = form.querySelector('button');
      button.disabled = true;
      try {
        const response = await fetch('/generate', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ url: input.value })
        });
        if (!response.ok) throw new Error('Please enter a valid HTTP or HTTPS link.');
        const imageUrl = URL.createObjectURL(await response.blob());
        const image = document.createElement('img');
        image.id = 'qr';
        image.alt = 'QR code for ' + input.value;
        image.src = imageUrl;
        const download = document.createElement('a');
        download.href = imageUrl;
        download.download = 'qr-code.png';
        download.textContent = 'Download PNG';
        result.append(image, download);
      } catch (error) {
        const message = document.createElement('p');
        message.id = 'error';
        message.textContent = error.message;
        result.append(message);
      } finally {
        button.disabled = false;
      }
    });
  </script>
</body>
</html>"""
    )


@router.post("/generate", response_class=StreamingResponse)
def generate_qr_code(payload: QRCodeRequest):
    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(str(payload.url))
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")
    image_buffer = BytesIO()
    image.save(image_buffer, format="PNG")
    image_buffer.seek(0)
    return StreamingResponse(image_buffer, media_type="image/png")
