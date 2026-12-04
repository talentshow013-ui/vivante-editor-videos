"""Sin banco de filtros Kaldi: solo lo necesita la clonación de voz (CAMPPlus), que evp-voz tiene bloqueada."""


def fbank(*_args, **_kwargs):
    raise RuntimeError("CLONACION_NO_DISPONIBLE: la clonación de voz necesita torchaudio, que hoy obliga a un torch "
                       "con avisos de seguridad. Se usa la voz base del modelo.")
