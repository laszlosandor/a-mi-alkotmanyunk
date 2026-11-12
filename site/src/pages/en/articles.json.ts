import type { APIRoute } from 'astro';
import { getUnits } from '../../lib/constitution';
import { previews } from '../../lib/previews';

export const GET: APIRoute = async () =>
  new Response(JSON.stringify(previews(await getUnits(), 'en')), {
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
  });
