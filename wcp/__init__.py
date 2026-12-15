"""wcp: a weight change pipeline.

    propose an edit -> apply it to the weights -> verify over several seeds
    -> keep or revert -> log everything

Every part is a plug-in found by name in a registry, so you can add your own
proposer, edit, verifier or acceptance rule without touching the loop.
"""
__version__ = "0.1.0"
