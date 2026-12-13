"""dudak-1 imaji GPU'suz kontrol: venv'ler, ust kod ice aktarimi, MediaPipe, lisans disi paket yoklugu.
(Mamto'nun kendi yama/surucu kodu depoda DEGIL; burada yalniz ust kaynak ve paketler denetlenir.)"""
import json
import subprocess
import sys

KOK = '/opt/dudak'
sonuc = {}


def calis(ad, py, kod):
    r = subprocess.run([f'{KOK}/{py}/bin/python', '-c', kod], capture_output=True, text=True, timeout=600)
    sonuc[ad] = {'ok': r.returncode == 0, 'cikti': (r.stdout.strip() or r.stderr.strip()[-600:])[-600:]}


ORTAK = ("import torch, torchvision, cv2, mediapipe as mp, numpy, json; fm = mp.solutions.face_mesh.FaceMesh(); "
         "print(json.dumps({'torch': torch.__version__, 'cuda_derleme': torch.version.cuda, 'mediapipe': mp.__version__, "
         "'numpy': numpy.__version__, 'cv2': cv2.__version__}))")
calis('ls_paketler', 'venv_ls', ORTAK + "; import diffusers, transformers, decord, kornia, librosa, accelerate; "
      "print(diffusers.__version__, transformers.__version__)")
calis('mt_paketler', 'venv_mt', ORTAK + "; import diffusers, transformers, librosa, accelerate; "
      "print(diffusers.__version__, transformers.__version__)")
# LatentSync: face_detector yamasi oturumda uygulanir; ice aktarma denetimi icin gecici insightface koku (yalniz test)
calis('ls_ust_kod', 'venv_ls', "import sys, types; m = types.ModuleType('insightface'); a = types.ModuleType('insightface.app'); "
      "a.FaceAnalysis = None; sys.modules['insightface'] = m; sys.modules['insightface.app'] = a; "
      f"sys.path.insert(0, '{KOK}/LatentSync'); "
      "import latentsync.pipelines.lipsync_pipeline, latentsync.models.unet, latentsync.whisper.audio2feature; "
      "from diffusers import DDIMScheduler; DDIMScheduler.from_pretrained('/opt/dudak/LatentSync/configs'); print('LatentSync ice aktarma OK')")
calis('mt_ust_kod', 'venv_mt', f"import sys; sys.path.insert(0, '{KOK}/MuseTalk'); "
      "import musetalk.utils.utils, musetalk.utils.audio_processor, musetalk.models.unet, musetalk.models.vae; "
      "print('MuseTalk ice aktarma OK (preprocessing/face_parsing kullanilmaz)')")
calis('lisans_disi_yok', 'venv_ls', "import importlib.util as u; bad=[m for m in ('insightface','mmcv','mmpose','mmdet') "
      "if u.find_spec(m)]; print('yok' if not bad else bad); raise SystemExit(1 if bad else 0)")
sonuc['hepsi_ok'] = all(v['ok'] for v in sonuc.values() if isinstance(v, dict))
print(json.dumps(sonuc, indent=1))
sys.exit(0 if sonuc['hepsi_ok'] else 1)
