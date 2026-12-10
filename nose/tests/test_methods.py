import testit


def test_with_add_links_method_success():
    testit.addLinks(
        url="https://test01.example",
        title="Example01",
        description="Example01 description",
        type=testit.LinkType.ISSUE)
    testit.addLinks(
        url="https://test02.example",
        title="Example02",
        description="Example02 description",
        type=testit.LinkType.ISSUE)

    assert True


def test_with_add_links_method_failed():
    testit.addLinks(
        url="https://test01.example",
        title="Example01",
        description="Example01 description",
        type=testit.LinkType.ISSUE)
    testit.addLinks(
        url="https://test02.example",
        title="Example02",
        description="Example02 description",
        type=testit.LinkType.ISSUE)

    assert False


def test_with_add_attachments_method_success():
    with testit.step('Attachments'):
        testit.addAttachments("Content", True, "file01.txt")
        testit.addAttachments("../resources/attachments/file02.txt")

        attachment_paths = ["../resources/attachments/file03.txt", "../resources/attachments/file04.txt"]
        testit.addAttachments(attachment_paths)

    assert True


def test_with_add_attachments_method_failed():
    with testit.step('Attachments'):
        testit.addAttachments("Content", True, "file01.txt")
        testit.addAttachments("../resources/attachments/file02.txt")

        attachment_paths = ["../resources/attachments/file03.txt", "../resources/attachments/file04.txt"]
        testit.addAttachments(attachment_paths)

    assert False


def test_with_add_message_method_success():
    testit.addMessage("Message")

    assert True


def test_with_add_message_method_failed():
    testit.addMessage("Message")

    assert False


def test_with_add_work_item_ids_method_success():
    testit.addWorkItemIds("554", 555)

    assert True


def test_with_add_work_item_ids_method_failed():
    testit.addWorkItemIds("123", 321)

    assert False


def test_with_all_methods_success():
    testit.addLinks(
        url="https://test01.example",
        title="Example01",
        description="Example01 description",
        type=testit.LinkType.ISSUE)
    testit.addLinks(
        url="https://test02.example",
        title="Example02",
        description="Example02 description",
        type=testit.LinkType.ISSUE)

    with testit.step('Attachments'):
        testit.addAttachments("Content", True, "file01.txt")
        testit.addAttachments("../resources/attachments/file02.txt")

        attachment_paths = ["../resources/attachments/file03.txt", "../resources/attachments/file04.txt"]
        testit.addAttachments(attachment_paths)

    testit.addMessage("Message")
    testit.addWorkItemIds("554", 555)

    assert True


def test_with_all_methods_failed():
    testit.addLinks(
        url="https://test01.example",
        title="Example01",
        description="Example01 description",
        type=testit.LinkType.ISSUE)
    testit.addLinks(
        url="https://test02.example",
        title="Example02",
        description="Example02 description",
        type=testit.LinkType.ISSUE)

    with testit.step('Attachments'):
        testit.addAttachments("Content", True, "file01.txt")
        testit.addAttachments("../resources/attachments/file02.txt")

        attachment_paths = ["../resources/attachments/file03.txt", "../resources/attachments/file04.txt"]
        testit.addAttachments(attachment_paths)

    testit.addMessage("Message")
    testit.addWorkItemIds("123", 321)

    assert False
