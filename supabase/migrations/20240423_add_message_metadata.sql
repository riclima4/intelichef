-- =============================================================================
-- Migration: Add metadata column to messages
-- =============================================================================

ALTER TABLE public.messages 
ADD COLUMN IF NOT EXISTS metadata JSONB;

COMMENT ON COLUMN public.messages.metadata IS 'Stores structured data like recipes, ingredients, etc.';
