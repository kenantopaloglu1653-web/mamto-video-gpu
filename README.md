# mamto-video-gpu

Mamto Video Studio için bulut GPU imajı: RunPod resmî PyTorch imajı (CUDA 13.0) + ComfyUI v0.48.2 + sabit commit'teki üç düğüm (WanVideoWrapper, VideoHelperSuite, KJNodes).

- **Model içermez.** Modeller çalışma anında RunPod Global Volume'dan okunur (`/workspace-global/mvs-modeller`).
- Bu depoda yalnızca imaj derleme dosyaları bulunur: uygulama kodu, API anahtarı ve kullanıcı verisi yoktur.
- Derleme: Actions → **MVS GPU imajı** → Run workflow. Derlenen imaj `ghcr.io/<sahip>/mamto-video-gpu:<etiket>` adresine yüklenir; derleme sırasında GPU'suz kontroller de çalışır.

Lisanslar: ComfyUI (GPL-3.0) ve düğümler kendi lisanslarıyla derleme sırasında kaynaklarından indirilir.

## İnce imaj (optimizasyon sürümü, `docker/Dockerfile.slim`)
- Tek PyTorch kurulumu (2.9.1 cu130). Temel imaj `nvidia/cuda:13.0.2-base-ubuntu24.04`; SSH ve Jupyter yok.
- SageAttention 2.2, GPU'suz derleniyor. Hedef mimariler sm_86 (A6000), sm_89 (RTX 4090 / L40S) ve sm_120 (RTX 5090).
- İş akışı: `MVS GPU imaji (ince)`, varsayılan etiket `ince-1`.
- Durum: GPU'da test edilmedi.
