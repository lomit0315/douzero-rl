# Import and patch numpy before importing rlcard
import numpy as np
import sys

# Create a patched version of numpy.ndarray that includes tostring method
# This is the most reliable way to fix the compatibility issue
if not hasattr(np.ndarray, 'tostring'):
    # Create a custom ndarray subclass that includes the tostring method
    class PatchedNDArray(np.ndarray):
        def tostring(self):
            """Compatibility method for deprecated numpy tostring()"""
            return self.tobytes()
    
    # Monkey patch numpy.array to return our patched arrays
    original_array = np.array
    original_asarray = np.asarray
    original_zeros = np.zeros
    original_ones = np.ones
    original_empty = np.empty
    
    def patched_array(*args, **kwargs):
        arr = original_array(*args, **kwargs)
        return arr.view(PatchedNDArray)
    
    def patched_asarray(*args, **kwargs):
        arr = original_asarray(*args, **kwargs)
        return arr.view(PatchedNDArray)
        
    def patched_zeros(*args, **kwargs):
        arr = original_zeros(*args, **kwargs)
        return arr.view(PatchedNDArray)
        
    def patched_ones(*args, **kwargs):
        arr = original_ones(*args, **kwargs)
        return arr.view(PatchedNDArray)
        
    def patched_empty(*args, **kwargs):
        arr = original_empty(*args, **kwargs)
        return arr.view(PatchedNDArray)
    
    # Replace numpy functions
    np.array = patched_array
    np.asarray = patched_asarray
    np.zeros = patched_zeros
    np.ones = patched_ones
    np.empty = patched_empty

# Now import rlcard after patching numpy
import rlcard
from .leduc_holdem_random_model import LeducHoldemRandomModelSpec
from .doudizhu_random_model import DoudizhuRandomModelSpec


# Register Leduc Holdem Random Model
rlcard.models.registration.model_registry.model_specs['leduc-holdem-random'] = LeducHoldemRandomModelSpec()

# Register Doudizhu Random Model
rlcard.models.registration.model_registry.model_specs['doudizhu-random'] = DoudizhuRandomModelSpec()

# The models we are concerned
MODEL_IDS = {}
MODEL_IDS['leduc-holdem'] = [
        'leduc-holdem-random',
        'leduc-holdem-cfr',
        'leduc-holdem-rule-v1',
        ]

MODEL_IDS['doudizhu'] = [
        'doudizhu-random',
        'doudizhu-rule-v1',
        ]



