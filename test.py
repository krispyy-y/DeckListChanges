import main

def test_getNumAndName_Extra():
    """
    Testing getNumAndName() with extra data at the end
    """
    
    line = "1 Avacyn, Angel of Horror (FRC) 7"
    line = line.split()

    actual = main.getNumAndName(line)

    expected = (1, 'Avacyn, Angel of Horror')

    assert(expected == actual)

def test_getNumAndName_Bare():
    """
    Testing getNumAndName() with bare data
    """
    
    line = "1 Avacyn, Angel of Horror"
    line = line.split()

    actual = main.getNumAndName(line)

    expected = (1, 'Avacyn, Angel of Horror')

    assert(expected == actual)

def test_getChanges():
    before = {(1, 'DemonicTaskmaster'), (1, 'DemonicTaskmaster'), (1, 'DemonicTaskmaster')}