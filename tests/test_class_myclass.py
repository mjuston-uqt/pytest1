import pytest
from scripts.myclass import MyClass
from scripts.myexception import MyExceptionError

class TestMyClass:
    def test_run_raises_exception(self):
        """Test that run raises MyExceptionError exception."""
        c = MyClass()
        with pytest.raises(MyExceptionError):
            c.run()
            