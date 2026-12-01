from landscapegen.wavefunction import Wavefunction


def test_collapsed_1():
    wavefunction = [
        [{"Grass": 1}],
    ]
    wf = Wavefunction(wf=wavefunction)
    collapsed = wf.collapsed
    expected = True
    assert collapsed == expected


def test_collapsed_2():
    wavefunction = [[{"Grass": 1}, {"Grass": 1}], [{"Sand": 1}, {"Water": 2}]]
    wf = Wavefunction(wavefunction)
    collapsed = wf.collapsed
    expected = True
    assert collapsed == expected


def test_collapsed_3():
    wavefunction = [
        [{"Grass": 1, "Water": 1}, {"Grass": 1}],
        [{"Sand": 2}, {"Water": 4}],
    ]
    wf = Wavefunction(wf=wavefunction)
    collapsed = wf.collapsed
    expected = False
    assert collapsed == expected


def test_collapsed_4():
    wavefunction = [
        [{"Grass": 1}, {"Grass": 2}],
        [{"Grass": 1, "Water": 2, "Lava": 0.5}, {"Grass": 2, "Water": 10}],
    ]
    wf = Wavefunction(wf=wavefunction)
    collapsed = wf.collapsed
    expected = False
    assert collapsed == expected
