from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock, patch

from emote.picker import EmojiPicker
from emote import user_data


class PickerWindowPositionTests(TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        patcher = patch("emote.user_data.SHELVE_PATH", directory.name + "/user_data")
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_defaults_to_positioning_at_the_pointer(self):
        self.assertTrue(user_data.load_position_at_pointer())

    def test_preference_persists(self):
        user_data.update_position_at_pointer(False)

        self.assertFalse(user_data.load_position_at_pointer())

    @patch("emote.picker.x11_window.position_picker_at_pointer")
    @patch("emote.picker.x11_window.center_picker")
    def test_on_map_positions_at_pointer_by_default(self, center, position_at_pointer):
        surface = Mock()
        picker = SimpleNamespace(get_surface=Mock(return_value=surface))

        EmojiPicker.on_map(picker, None)

        position_at_pointer.assert_called_once_with(surface)
        center.assert_not_called()

    @patch("emote.picker.x11_window.position_picker_at_pointer")
    @patch("emote.picker.x11_window.center_picker")
    def test_on_map_centers_when_preference_is_off(self, center, position_at_pointer):
        user_data.update_position_at_pointer(False)
        surface = Mock()
        picker = SimpleNamespace(get_surface=Mock(return_value=surface))

        EmojiPicker.on_map(picker, None)

        center.assert_called_once_with(surface)
        position_at_pointer.assert_not_called()
