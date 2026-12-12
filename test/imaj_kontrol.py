"""Imaj icinde calisir (GPU'suz CI): PyTorch/CUDA surumu, ComfyUI, dugumler, model yolu yapilandirmasi.
Cikti: JSON rapor (stdout). Basarisiz kontrol -> cikis kodu 1."""
import json, os, subprocess, sys
r, ok = {}, True
def k(ad, kosul, deger, zorunlu=True):
    global ok
    r[ad] = {'ok': bool(kosul), 'deger': deger, 'zorunlu': zorunlu}
    if zorunlu:
        ok &= bool(kosul)
import torch
k('torch', torch.__version__.startswith('2.'), torch.__version__)
k('torch_cuda_13', str(torch.version.cuda).startswith('13.'), torch.version.cuda)
k('cudnn', torch.backends.cudnn.version() is not None, torch.backends.cudnn.version())
try:
    arch = torch._C._cuda_getArchFlags().split()          # derlenmis mimariler (GPU olmadan da okunur)
except Exception:
    arch = []
k('sm_89_rtx4090', any(a in arch for a in ('sm_89', 'sm_90', 'sm_100', 'sm_120')) or 'compute_89' in str(arch), arch)
k('sm_120_rtx5090', 'sm_120' in arch, arch, zorunlu=False)
sys.path.insert(0, '/opt/ComfyUI')
git = lambda d: subprocess.run(['git', '-C', d, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
tag = subprocess.run(['git', '-C', '/opt/ComfyUI', 'describe', '--tags'], capture_output=True, text=True).stdout.strip()
k('comfyui_surum', tag == os.environ.get('COMFY_BEKLENEN', 'v0.48.2'), tag)
for d, c in (('ComfyUI-WanVideoWrapper', 'a7439db30bed0c5b5fa437d77ae8a7bb220dfd00'),
             ('ComfyUI-VideoHelperSuite', '775ae691ecbab6a6d09a2c186f95d130cf8a10d3'),
             ('ComfyUI-KJNodes', '2a64f592a9b27166642527dd42f759bc73431286')):
    k(f'dugum_{d}', git(f'/opt/ComfyUI/custom_nodes/{d}') == c, git(f'/opt/ComfyUI/custom_nodes/{d}'))
import folder_paths  # ComfyUI
from utils.extra_config import load_extra_path_config
load_extra_path_config('/opt/ComfyUI/extra_model_paths.yaml')
for tur in ('checkpoints', 'diffusion_models', 'text_encoders', 'vae', 'audio_encoders', 'upscale_models'):
    yollar = folder_paths.get_folder_paths(tur)
    k(f'model_yolu_{tur}', any(p.startswith('/workspace-global/mvs-modeller/') for p in yollar), yollar)
dosyalar = folder_paths.get_filename_list('diffusion_models')
k('sahte_depo_okundu', 'test_model.safetensors' in dosyalar, dosyalar)
k('ffmpeg', subprocess.run(['ffmpeg', '-version'], capture_output=True).returncode == 0, 'ffmpeg')
k('sshd_baslatici', os.path.exists('/start.sh'), '/start.sh')
print(json.dumps({'ok': ok, 'kontroller': r}, ensure_ascii=False, indent=1))
sys.exit(0 if ok else 1)
