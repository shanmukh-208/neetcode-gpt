import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        exp=np.exp(z-np.max(z))
        den=np.sum(exp)
        sm_z=exp/den
        # Hint: subtract max(z) for numerical stability before computing exp
        return np.round(sm_z, 4)
        pass
