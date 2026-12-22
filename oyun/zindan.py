from fabrika.dusman_factory import DusmanFactory
from model.esya import CanIksiri, GucIksiri
from oyun.oda import Oda


class Zindan:
    """Sırayla geçilen odalardan oluşan zindan.
    'for oda in zindan:' yazabilmek için __iter__ ve __len__ tanımlı."""

    def __init__(self):
        self._odalar = [
            Oda(1, dusman=DusmanFactory.olustur("goblin")),
            Oda(2, esyalar=[CanIksiri(), GucIksiri()]),
            Oda(3, dusman=DusmanFactory.olustur("iskelet")),
            Oda(4, dusman=DusmanFactory.olustur("ork")),
            Oda(5, dusman=DusmanFactory.olustur("ejderha")),
        ]

    def __iter__(self):
        return iter(self._odalar)

    def __len__(self):
        return len(self._odalar)
