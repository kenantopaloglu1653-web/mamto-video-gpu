# Mamto Video Studio - bulut GPU imaji: RunPod resmi PyTorch imaji + ComfyUI v0.48.2 + sabit dugumler. MODEL ICERMEZ.
# Modeller RunPod Global Volume'dan (/workspace-global/mvs-modeller) okunur; her uretimde yeniden indirilmez.
# Temel imaj: runpod/pytorch:1.0.3-cu1300-torch280-ubuntu2404 (CUDA 13.0 calisma ortami, SSH = PUBLIC_KEY, /start.sh).
# Icindeki torch 2.8.0+cu129 oldugundan PyTorch 2.9.1 cu130 ayrica kurulur (ComfyUI README: cu130+ gerekir).
# Durum: imaj henuz DERLENMEDI ve GPU'da TEST EDILMEDI. Derleme: docker/IMAJ_DERLEME.md
ARG TEMEL=runpod/pytorch:1.0.3-cu1300-torch280-ubuntu2404
FROM ${TEMEL}

ARG TORCH_SURUM=2.9.1
ARG TORCHVISION_SURUM=0.24.1
ARG TORCHAUDIO_SURUM=2.9.1
ARG TORCH_INDEKS=https://download.pytorch.org/whl/cu130
ARG COMFY_SURUM=v0.48.2
ARG WANVIDEO_COMMIT=a7439db30bed0c5b5fa437d77ae8a7bb220dfd00
ARG VHS_COMMIT=775ae691ecbab6a6d09a2c186f95d130cf8a10d3
ARG KJNODES_COMMIT=2a64f592a9b27166642527dd42f759bc73431286
ENV DEBIAN_FRONTEND=noninteractive PIP_NO_CACHE_DIR=1 PIP_BREAK_SYSTEM_PACKAGES=1 PYTHONUNBUFFERED=1 MVS_COMFY=/opt/ComfyUI MVS_IMAJ=1

RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg git curl rsync jq procps \
    && rm -rf /var/lib/apt/lists/*

# Temel imajdaki torch 2.8.0+cu129 (ilk derlemenin kontrolunde goruldu); ComfyUI v0.48.2 cu130+ ister -> cu130 tekerlekleri
RUN python3 -m pip install --index-url ${TORCH_INDEKS} torch==${TORCH_SURUM} torchvision==${TORCHVISION_SURUM} torchaudio==${TORCHAUDIO_SURUM}

# requirements icindeki torch satirlari atlanir (yukaridaki cu130 surumu korunur)
RUN git clone --depth 1 --branch ${COMFY_SURUM} https://github.com/comfyanonymous/ComfyUI /opt/ComfyUI \
    && grep -viE '^(torch|torchvision|torchaudio)([=<> ]|$)' /opt/ComfyUI/requirements.txt > /tmp/req.txt \
    && python3 -m pip install -r /tmp/req.txt && touch /opt/ComfyUI/.mvs_pip_tamam

RUN set -e; cd /opt/ComfyUI/custom_nodes; \
    for s in "kijai/ComfyUI-WanVideoWrapper ${WANVIDEO_COMMIT}" "Kosinkadink/ComfyUI-VideoHelperSuite ${VHS_COMMIT}" \
             "kijai/ComfyUI-KJNodes ${KJNODES_COMMIT}"; do \
      r=${s% *}; c=${s#* }; d=$(basename $r); git clone -q https://github.com/$r $d; \
      (cd $d && git checkout -q $c && if [ -f requirements.txt ]; then grep -viE '^(torch|torchvision|torchaudio)([=<> ]|$)' requirements.txt > /tmp/r_$d.txt; python3 -m pip install -r /tmp/r_$d.txt; fi && touch .mvs_pip_tamam); \
    done

COPY docker/extra_model_paths.yaml /opt/ComfyUI/extra_model_paths.yaml
RUN python3 -c "import torch; v=torch.version.cuda; print('torch', torch.__version__, 'cuda', v); assert v and v.startswith('13.'), 'cu130 degil'" \
    && python3 -c "import sys; sys.path.insert(0,'/opt/ComfyUI'); import comfy.options; print('ComfyUI iceri aktarildi')"
# Giris noktasi temel imajdan gelir (/start.sh: SSH + bekleme). Program kendi komutlarini SSH ile calistirir.
