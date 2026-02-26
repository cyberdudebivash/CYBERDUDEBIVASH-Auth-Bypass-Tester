import pytest
from auth_bypass_tester import CyberDudeBivashAuthTester

@pytest.fixture
def tester():
    config = {
        'target_urls': ["https://httpbin.org/status/200"],
        'success_keywords': ['ok']
    }
    return CyberDudeBivashAuthTester(config)

@pytest.mark.asyncio
async def test_basic_get(tester):
    import aiohttp
    async with aiohttp.ClientSession() as session:
        result = await tester.test_bypass(session, "https://httpbin.org/status/200")
    assert any(r['bypass'] for r in result['results'])  # Should detect basic GET as success if keyword matches

# Run with: pytest tests/test_auth_bypass.py