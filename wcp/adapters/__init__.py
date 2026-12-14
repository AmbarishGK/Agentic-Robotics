from . import numpy_mlp  # noqa: F401  (registers the numpy adapter)

try:  # the torch adapter is optional
    from . import torch_module  # noqa: F401
except ImportError:  # torch not installed
    pass
