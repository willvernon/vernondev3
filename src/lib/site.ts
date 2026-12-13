import { parse } from "yaml";
// ?raw imports the file as text and lets the dev server watch it, so yaml edits show on reload.
import rawSite from "../data/site.yaml?raw";
import { getCollection } from "astro:content";

type Entry = { role: string; company: string; dates: string; detail?: string };

export type Site = {
  name: string;
  url: string;
  positioning: string;
  currently: string;
  email: string;
  github_url: string;
  linkedin_url: string;
  resume_url: string;
  resume_filename: string;
  education: { degree: string; institution: string; dates: string; detail?: string }[];
  certifications: { title: string; issuer: string; date: string }[];
  experience: Entry[];
  additional_experience?: Entry[];
  plugins?: { title: string; year: number; summary: string; github: string }[];
};

// Parsed at build time; every page is plain HTML after that.
export const site: Site = parse(rawSite);

// Projects sorted newest year first; `order` (lowest first) breaks ties within a year.
export async function getProjects() {
  const all = await getCollection("projects");
  return all.sort((a, b) => b.data.year - a.data.year || a.data.order - b.data.order);
}
