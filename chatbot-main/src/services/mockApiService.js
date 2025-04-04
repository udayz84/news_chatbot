// Get API keys from environment variables
const newsApiKey = process.env.NEXT_PUBLIC_NEWS_API_KEY;
const astroApiKey = process.env.NEXT_PUBLIC_ASTRO_DATA_API_KEY;
const forceMockApis = process.env.NEXT_PUBLIC_USE_MOCK_APIS === 'true'; 